#!/usr/bin/env python3
"""「ことぺた」の画像セットを作る。Python 3.9 以上で動く。

  python3 make_stamp_set.py make "白と茶色のぶち猫" --name うちの猫
  python3 make_stamp_set.py                             説明と名前を端末で入力する
  python3 make_stamp_set.py add うちの猫.json "会議や仕事の連絡で使うスタンプ" --count 10
  python3 make_stamp_set.py init my-cat.json             設定ファイルのひな形を作る
  python3 make_stamp_set.py generate my-cat.json         設定ファイルから画像を作る
  python3 make_stamp_set.py pack 画像フォルダ --name うちの猫

make と pack は --name でフォルダと ZIP の名前を決める。--id があればそちらを使う。
make でどちらも省くとマイスタンプになる。
make は同じ名前で設定ファイルも作る。generate は設定ファイル名から拡張子を除いた名前を使う。
フォルダと ZIP には同じ stamp-set.json と images/ が入る。
make、add、generate には ChatGPT でログインした Codex CLI が必要。pack は Python だけで動く。
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import contextmanager
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile

ID = re.compile(r"[a-z0-9][a-z0-9_-]{0,39}")
IMAGE_TYPES = {".png", ".webp"}
SYSTEM_FILES = {".DS_Store", "Thumbs.db", "desktop.ini"}
MAX_STAMPS = 200
MAX_ZIP = 50 * 1024 * 1024
DEFAULT_NAME = "マイスタンプ"
STAMP_PROPERTIES = {
    "id": {"type": "string"},
    "label": {"type": "string"},
    "pose": {"type": "string"},
    "use": {"type": "string"},
    "keywords": {"type": "array", "items": {"type": "string"}},
    "group": {"type": "string"},
}
ADD_SCHEMA = {
    "type": "object",
    "properties": {
        "stamps": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": STAMP_PROPERTIES,
                "required": list(STAMP_PROPERTIES),
                "additionalProperties": False,
            },
        },
    },
    "required": ["stamps"],
    "additionalProperties": False,
}

TEMPLATE = {
    "id": "my-cat",
    "name": "うちの猫",
    "author": "",
    "license": "",
    "reference": "",
    "character": "白と茶色のぶち猫。丸い体、小さな耳、太い黒の輪郭線、フラットな塗り",
    "style": "メッセージアプリのスタンプ。太い白のふち取り。1 体だけを全身で描く",
    "draw_label": True,
    "fallback": ["arigato", "iine"],
    "stamps": [
        {"id": "ohayo", "label": "おはよう", "pose": "片手を上げて笑顔で挨拶する",
         "use": "朝の挨拶や、起きた報告に。", "keywords": ["おはよ", "起きた"], "group": "挨拶"},
        {"id": "arigato", "label": "ありがとう", "pose": "両手を前でそろえてお辞儀する",
         "use": "お礼や感謝を伝えるときに。", "keywords": ["感謝", "助かった"], "group": "挨拶"},
        {"id": "iine", "label": "いいね！", "pose": "親指を立てて目を輝かせる",
         "use": "相手の話をほめるときや、賛成するときに。", "keywords": ["最高", "すごい"], "group": "反応"},
        {"id": "oyasumi", "label": "おやすみ", "pose": "枕を抱いて目を閉じる",
         "use": "寝る前の挨拶に。", "keywords": ["寝る", "また明日"], "group": "挨拶"},
        {"id": "ryokai", "label": "りょうかい", "pose": "片手を額に当てて敬礼する",
         "use": "頼まれたことを引き受けるときに。", "keywords": ["了解", "わかった"], "group": "返事"},
        {"id": "otsukare", "label": "おつかれさま", "pose": "湯気の立つお茶を両手で差し出す",
         "use": "仕事や勉強を終えた相手をねぎらうときに。", "keywords": ["お疲れ", "終わった"], "group": "挨拶"},
        {"id": "konnichiwa", "label": "こんにちは", "pose": "にっこり笑って両手を振る",
         "use": "昼の挨拶に。", "keywords": ["やっほー", "こんちは"], "group": "挨拶"},
        {"id": "ittekimasu", "label": "いってきます", "pose": "かばんを肩にかけて振り返る",
         "use": "外出を知らせるときに。", "keywords": ["行ってきます", "出発"], "group": "挨拶"},
        {"id": "itterasshai", "label": "いってらっしゃい", "pose": "片手を大きく振って見送る",
         "use": "出かける相手に。", "keywords": ["行ってらっしゃい", "気をつけて"], "group": "挨拶"},
        {"id": "tadaima", "label": "ただいま", "pose": "ほっとした顔でかばんを下ろす",
         "use": "帰宅を知らせるときに。", "keywords": ["帰った", "帰宅"], "group": "挨拶"},
        {"id": "okaeri", "label": "おかえり", "pose": "両手を広げて笑顔で迎える",
         "use": "帰ってきた相手に。", "keywords": ["お帰り", "待ってた"], "group": "挨拶"},
        {"id": "gomen", "label": "ごめんね", "pose": "眉を下げて顔の前で両手を合わせる",
         "use": "失敗を謝るときに。", "keywords": ["ごめん", "すみません"], "group": "返事"},
        {"id": "onegai", "label": "お願いします", "pose": "胸の前で両手を組んで見上げる",
         "use": "相手に何かを頼むときに。", "keywords": ["お願い", "頼む"], "group": "返事"},
        {"id": "daijobu", "label": "だいじょうぶ", "pose": "笑って片手で胸をたたく",
         "use": "心配している相手を安心させるときに。", "keywords": ["大丈夫", "平気"], "group": "返事"},
        {"id": "matte", "label": "ちょっと待って", "pose": "汗をかきながら手のひらを前に向ける",
         "use": "もう少し時間がほしいときに。", "keywords": ["待ってて", "もう少し"], "group": "返事"},
        {"id": "omedeto", "label": "おめでとう", "pose": "笑顔で花束を差し出す",
         "use": "誕生日や合格を祝うときに。", "keywords": ["誕生日", "お祝い"], "group": "反応"},
        {"id": "ganbatte", "label": "がんばって", "pose": "両手にポンポンを持って応援する",
         "use": "挑戦する相手を励ますときに。", "keywords": ["頑張って", "応援"], "group": "反応"},
        {"id": "yatta", "label": "やったー！", "pose": "両手を上げて飛び跳ねる",
         "use": "うれしい知らせに喜ぶときに。", "keywords": ["嬉しい", "できた"], "group": "反応"},
        {"id": "honto", "label": "ほんと？", "pose": "目を丸くして両手を頬に当てる",
         "use": "思いがけない話に驚いたときに。", "keywords": ["本当", "まさか"], "group": "反応"},
        {"id": "matane", "label": "またね", "pose": "片目をつぶって手を振る",
         "use": "会話を終えるときに。", "keywords": ["また今度", "バイバイ"], "group": "挨拶"},
    ],
}


def fail(message):
    sys.exit("エラー: " + message)


def check_id(value):
    if not ID.fullmatch(value):
        fail(f"id「{value}」は、半角の英小文字・数字・ハイフン・アンダースコアで 40 文字までにしてください。")


def load(path):
    try:
        config = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"{path} がありません。先に init で作ってください。")
    except json.JSONDecodeError as error:
        fail(f"{path} の {error.lineno} 行目を JSON として読めません。")
    stamps = config.get("stamps") or fail("stamps にスタンプを書いてください。")
    if len(stamps) > MAX_STAMPS:
        fail(f"スタンプは 1 セット {MAX_STAMPS} 枚までです。")
    ids = [stamp.get("id", "") for stamp in stamps]
    for value in [config.get("id", ""), *ids]:
        check_id(value)
    if len(set(ids)) != len(ids):
        fail("stamps の id が重複しています。")
    if not config.get("name") or not all(stamp.get("label") for stamp in stamps):
        fail("name と、すべての stamps の label を書いてください。")
    return config


def prompt_for(config, stamp):
    lines = [
        "画像作成の機能（imagegen）で、次の画像を 1 枚だけ作ってください。ファイルの保存やほかの作業はしないでください。",
        "投稿に付けるスタンプの画像を 1 枚作ってください。",
        f"キャラクター: {config.get('character', '')}",
        f"絵柄: {config.get('style', '')}",
        f"ポーズと表情: {stamp.get('pose') or stamp['label']}",
        "背景は完全に透明にし、影や地面を描かない。キャラクターと文字を画像の中に収め、端で切らない。",
    ]
    if config.get("reference"):
        lines.append("参照画像と同じキャラクターにする。顔、体形、色、線の太さを変えない。")
    if config.get("draw_label", True):
        lines.append(f"下に「{stamp['label']}」という文字だけを、小さく表示しても読める太い文字で正確に書く。文字にも白いふちを付ける。")
    else:
        lines.append("文字は書かない。")
    return "\n".join(lines)


def require_codex():
    if not shutil.which("codex"):
        fail("Codex をインストールして ChatGPT でログインしてください。")


def run_codex(command, prompt):
    result = subprocess.run([*command, "--", prompt], stdin=subprocess.DEVNULL, capture_output=True)
    if result.returncode:
        tail = "\n".join(result.stderr.decode(errors="replace").rstrip().splitlines()[-3:])
        raise RuntimeError(f"codex exec の終了コード: {result.returncode}\n{tail}".rstrip())
    return result.stdout


def generate_png(prompt, reference, target, old):
    with tempfile.TemporaryDirectory(dir=old) as work:
        command = ["codex", "exec", "--json", "--skip-git-repo-check", "-s", "read-only", "-C", Path(work).resolve()]
        if reference:
            command.extend(["-i", reference.resolve()])
        stdout = run_codex(command, prompt)
    try:
        event = json.loads(stdout.partition(b"\n")[0])
    except ValueError:
        raise RuntimeError("Codex の出力を JSON として読み取れません。") from None
    if not isinstance(event, dict) or event.get("type") != "thread.started":
        raise RuntimeError("Codex の thread.started を確認できません。")
    thread_id = event.get("thread_id")
    if not isinstance(thread_id, str) or not re.fullmatch(r"[\w-]+", thread_id):
        raise RuntimeError("Codex の thread_id を読み取れません。")
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    folder = home / "generated_images" / thread_id
    image = max((p for p in folder.glob("*.png") if p.is_file()), key=lambda p: p.stat().st_mtime_ns, default=None)
    if image is None:
        raise RuntimeError("Codex が作成した PNG が見つかりません。")
    partial = old / f"{target.stem}.part"
    shutil.copyfile(image, partial)
    partial.replace(target)


def complete(path):
    data = path.read_bytes()
    return data.startswith(b"\x89PNG\r\n\x1a\n") and data.endswith(b"\x00\x00\x00\x00IEND\xae\x42\x60\x82")


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def check_folder(folder, resumable=()):
    if not folder.exists():
        return
    images = folder / "images"
    if not folder.is_dir() or folder.is_symlink() or images.is_symlink():
        fail(f"{folder} を画像セットの保存先にできません。")
    has_manifest = (folder / "stamp-set.json").is_file()
    for path in folder.iterdir():
        if path == images and path.is_dir():
            continue
        if path.is_dir() or (not has_manifest and path.name not in SYSTEM_FILES):
            fail(f"{folder} に別のファイルがあります。画像セットの保存先を変えてください。")
    if has_manifest or not images.is_dir():
        return
    for path in images.iterdir():
        if path.is_symlink() or not path.is_file() or (path not in resumable and path.name not in SYSTEM_FILES):
            fail(f"{images} に別のファイルがあります。画像セットの保存先を変えてください。")


def move_aside(path, target):
    target.parent.mkdir(exist_ok=True)
    available = target
    number = 1
    while os.path.lexists(available):
        number += 1
        available = target.with_name(f"{target.stem}.{number}{target.suffix}")
    path.rename(available)


def write_set(config, stamps, images, folder):
    manifest = {"format": "stamp-set", "version": 1}
    manifest.update({key: config[key] for key in ("id", "name", "author", "license") if config.get(key)})
    ids = {stamp["id"] for stamp in stamps}
    fallback = [item for item in config.get("fallback", []) if item in ids]
    if fallback:
        manifest["fallback"] = fallback
    manifest["stamps"] = [
        {"id": stamp["id"], "file": f"images/{stamp['id']}{images[stamp['id']].suffix.lower()}",
         **{key: stamp[key] for key in ("label", "use", "keywords", "group") if stamp.get(key)}}
        for stamp in stamps
    ]
    image_dir = folder / "images"
    image_dir.mkdir(parents=True, exist_ok=True)
    files = ["stamp-set.json", *(entry["file"] for entry in manifest["stamps"])]
    unused = set(folder.iterdir()) | set(image_dir.iterdir())
    unused.difference_update([image_dir, *(folder / name for name in files)])
    old = folder.parent / (folder.name + ".old")
    if unused:
        old.mkdir(exist_ok=True)
        backup = Path(tempfile.mkdtemp(dir=old))
        for path in unused:
            target = backup / path.relative_to(folder)
            target.parent.mkdir(exist_ok=True)
            path.rename(target)
    for entry in manifest["stamps"]:
        source = images[entry["id"]]
        target = folder / entry["file"]
        if source != target:
            shutil.copyfile(source, target)
    write_json(folder / "stamp-set.json", manifest)
    output = folder.parent / (folder.name + ".zip")
    if output.is_file() or output.is_symlink():
        move_aside(output, old / output.name)
    with ZipFile(output, "x") as archive:
        for name in files:
            archive.write(folder / name, name, ZIP_DEFLATED if name == "stamp-set.json" else ZIP_STORED)
    if output.stat().st_size > MAX_ZIP:
        output.unlink()
        fail(f"{output} が 50 MB を超えたため削除しました。{folder} フォルダの中身を GitHub リポジトリに置いて"
             "「GitHub から追加」を使ってください。ZIP で読み込むときはセットを分けてください。")
    print(f"{output} を作りました（{len(stamps)} 枚、{output.stat().st_size / 1048576:.1f} MB）。")
    print(f"ことぺたの設定画面で {output} を読み込むか、{folder} フォルダの中身を GitHub リポジトリに置いてください。")


def init(args):
    if args.config.exists():
        fail(f"{args.config} は既にあります。")
    write_json(args.config, TEMPLATE)
    print(f"{args.config} を作りました。キャラクターとセリフを書き換えてから generate を実行してください。")


def output_name_and_id(name, set_id):
    if set_id is not None:
        check_id(set_id)
        return set_id, set_id
    set_id = name if ID.fullmatch(name) else "set-" + hashlib.sha256(name.encode("utf-8")).hexdigest()[:8]
    filename = re.sub(r'[/\\:*?"<>|\x00-\x1f\x7f-\x9f]', "_", name)
    filename = re.sub(r"[\s.]+$", "", filename.lstrip())
    return filename or set_id, set_id


def generation_config(args):
    if args.command != "make":
        return args.config, load(args.config)
    if not args.character.strip():
        fail("キャラクターの説明を入力してください。")
    filename, set_id = output_name_and_id(args.name, args.id)
    path = Path(f"{filename}.json")
    if not path.exists():
        if not args.name.strip() or len(args.name) > 60:
            fail("画像セットの名前を 1 文字以上 60 文字以内で入力してください。")
        if args.reference and not Path(args.reference).is_file():
            fail(f"参照画像 {args.reference} がありません。")
        write_json(path, {**TEMPLATE, "id": set_id, "name": args.name,
                          "character": args.character, "reference": args.reference or ""})
    config = load(path)
    if args.character != config.get("character"):
        fail(f"キャラクターの説明が違います。{path} の character を直してください。"
             "別の画像セットにするときは --name を変えてください。"
             "--id を指定した場合は --id を変えてください。")
    if args.reference is not None and args.reference != config.get("reference", ""):
        fail(f"--reference が {path} の reference と違います。参照画像を変えるときは {path} の reference を直してください。")
    if args.id is None and config["id"] != set_id and config["name"] != args.name:
        fail(f"{path} は別の画像セットの設定ファイルです。--id で別のファイル名を指定してください。")
    return path, config


def check_capacity(existing, count):
    if len(existing) + count > MAX_STAMPS:
        fail(f"スタンプは 1 セット {MAX_STAMPS} 枚までです。現在 {len(existing)} 枚あります。")


def check_conflicts(existing, stamps):
    ids = {stamp["id"] for stamp in existing}
    labels = {stamp["label"].strip() for stamp in existing}
    for stamp in stamps:
        if stamp["id"] in ids:
            fail(f"スタンプの id「{stamp['id']}」が重複しています。")
        if stamp["label"].strip() in labels:
            fail(f"スタンプの label「{stamp['label']}」が重複しています。")
        ids.add(stamp["id"])
        labels.add(stamp["label"].strip())


def validate_additions(result, existing, count):
    if not isinstance(result, dict) or result.keys() != {"stamps"}:
        fail("Codex の出力には stamps だけが必要です。")
    stamps = result["stamps"]
    if not isinstance(stamps, list) or len(stamps) != count:
        fail(f"Codex が返したスタンプの枚数が {count} 枚ではありません。")
    for number, stamp in enumerate(stamps, 1):
        if not isinstance(stamp, dict) or stamp.keys() != STAMP_PROPERTIES.keys():
            fail(f"追加する {number} 枚目の項目が正しくありません。")
        for key in ("id", "label", "pose", "use", "group"):
            if not isinstance(stamp[key], str) or not stamp[key].strip():
                fail(f"追加する {number} 枚目の {key} に文字がありません。")
        check_id(stamp["id"])
        for key, limit in (("label", 40), ("use", 200), ("group", 40)):
            if len(stamp[key]) > limit:
                fail(f"追加する {number} 枚目の {key} が {limit} 文字を超えています。")
        words = stamp["keywords"]
        if not isinstance(words, list) or len(words) > 30 or any(
            not isinstance(word, str) or not word.strip() or len(word) > 40 for word in words
        ):
            fail(f"追加する {number} 枚目の keywords は 1 個 40 文字以内で 30 個までです。")
    check_conflicts(existing, stamps)
    return stamps


def propose_stamps(config, description, count):
    existing = config["stamps"]
    if count < 1:
        fail("--count には 1 以上の整数を指定してください。")
    check_capacity(existing, count)
    if not description.strip():
        fail("足したいスタンプの説明を入力してください。")
    require_codex()
    used = [{"id": stamp["id"], "label": stamp["label"]} for stamp in existing]
    prompt = f"""追加するスタンプを {count} 枚考えてください。画像は作らず JSON だけを返してください。
キャラクター: {config.get('character', '')}
足したいスタンプの説明: {description}
既存のスタンプ: {json.dumps(used, ensure_ascii=False)}
既存のスタンプとも追加するスタンプ同士でも id と label を重複させないでください。
id: 半角英小文字か数字で始め、半角英小文字、数字、ハイフン、アンダースコアだけで 40 文字以内。
label: 画像に描くセリフ。40 文字以内。
pose: キャラクターのポーズと表情。
use: 投稿の本文がどんな場面のときに合うか。200 文字以内。
keywords: 本文に含まれると候補に出したい言葉。指定された言葉を含め、各 40 文字以内で 30 個まで。
group: 一覧の見出し。40 文字以内。"""
    with tempfile.TemporaryDirectory() as work:
        folder = Path(work).resolve()
        schema = folder / "schema.json"
        output = folder / "stamps.json"
        write_json(schema, ADD_SCHEMA)
        command = ["codex", "exec", "--skip-git-repo-check", "-s", "read-only", "-C", folder,
                   "--output-schema", schema, "-o", output]
        try:
            run_codex(command, prompt)
            result = json.loads(output.read_text(encoding="utf-8"))
        except (OSError, ValueError, RuntimeError) as error:
            fail(f"Codex から追加するスタンプを取得できませんでした: {error}")
    return validate_additions(result, existing, count)


@contextmanager
def add_lock(old):
    # save_config が設定ファイルを置き換えるため、別のファイルをロックする。
    old.mkdir(exist_ok=True)
    with (old / ".add.lock").open("a+b") as lock:
        if os.name == "nt":
            import msvcrt
            try:
                msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
            except OSError as error:
                fail(f"設定ファイルをロックできませんでした。もう一度 add を実行してください。{error}")
        else:
            import fcntl
            fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def save_config(path, config):
    path = path.resolve()
    with tempfile.TemporaryDirectory(dir=path.parent) as work:
        updated = Path(work) / path.name
        write_json(updated, config)
        shutil.copymode(path, updated)
        updated.replace(path)


def image_paths(folder, stamps):
    return {stamp["id"]: folder / "images" / f"{stamp['id']}.png" for stamp in stamps}


def pending_stamps(args, stamps, images, old):
    redo = set(args.redo or [])
    unknown = redo - {stamp["id"] for stamp in stamps}
    if unknown:
        fail("--redo の id が stamps にありません: " + "、".join(sorted(unknown)))
    for path in images.values():
        partial = old / f"{path.stem}.part"
        if partial.exists() and not path.exists() and complete(partial):
            path.parent.mkdir(parents=True, exist_ok=True)
            partial.replace(path)
    todo = [stamp for stamp in stamps if stamp["id"] in redo or not images[stamp["id"]].exists()]
    if args.limit is not None:
        todo = todo[:args.limit]
    return todo


def generation_paths(config_path, config):
    reference = None
    if config.get("reference"):
        reference = config_path.parent / config["reference"]
        if not reference.is_file():
            fail(f"参照画像 {reference} がありません。")
    folder = config_path.with_suffix("")
    images = image_paths(folder, config["stamps"])
    check_folder(folder, set(images.values()))
    return reference, images


def confirm_generation(args, count, action=""):
    if count > 40:
        print("ZIP が 50 MB を超える見込みです。ZIP で読み込むときはセットを分けてください。"
              "GitHub から追加するときはこのまま使えます。", flush=True)
    if not args.yes and input(f"{count} 枚を {action}Codex で作ります。作り始めますか？ [y/N] ").strip().lower() != "y":
        sys.exit("中止しました。")


def generate(args):
    if args.jobs < 1:
        fail("--jobs には 1 以上の整数を指定してください。")
    if args.command != "add":
        return generate_set(args)
    config = load(args.config)
    generation_paths(args.config, config)
    additions = propose_stamps(config, args.description, args.count)
    for stamp in additions:
        print(stamp["label"])
    confirm_generation(args, len(additions), f"{args.config} に足して ")
    with add_lock(args.config.with_suffix(".old")):
        generate_set(args, additions)


def generate_set(args, additions=None):
    config_path, config = generation_config(args)
    folder = config_path.with_suffix("")
    old = config_path.with_suffix(".old")
    reference, images = generation_paths(config_path, config)
    stamps = config["stamps"]
    if additions:
        check_capacity(stamps, len(additions))
        check_conflicts(stamps, additions)
        stamps.extend(additions)
        save_config(config_path, config)
        images.update(image_paths(folder, additions))
        todo = additions
    else:
        todo = pending_stamps(args, stamps, images, old)
        if args.dry_run:
            for stamp in todo:
                print(prompt_for(config, stamp))
            return
        if todo:
            require_codex()
            confirm_generation(args, len(todo))
    failed = []
    if todo:
        old.mkdir(exist_ok=True)
        (folder / "images").mkdir(parents=True, exist_ok=True)
        # 前の画像を除けておくと、途中で止まっても --redo なしの同じコマンドで続きから作れる。
        for stamp in todo:
            path = images[stamp["id"]]
            if path.exists():
                move_aside(path, old / f"{path.stem}.old.png")
        pool = ThreadPoolExecutor(max_workers=args.jobs)
        try:
            tasks = {
                pool.submit(generate_png, prompt_for(config, stamp), reference, images[stamp["id"]], old): stamp
                for stamp in todo
            }
            for number, task in enumerate(as_completed(tasks), 1):
                stamp = tasks[task]
                print(f"[{number}/{len(todo)}] {stamp['label']}", flush=True)
                try:
                    task.result()
                except (OSError, RuntimeError) as error:
                    print(f"  作れませんでした: {error}")
                    failed.append(stamp["id"])
        finally:
            pool.shutdown(cancel_futures=True)
        if failed:
            print("作れなかった id: " + "、".join(failed))
    ready = [stamp for stamp in stamps if images[stamp["id"]].exists()]
    if not ready:
        fail(f"画像が 1 枚もできていません。generate {config_path} で続きから作れます。")
    write_set(config, ready, images, folder)
    print(f"画像を作り直すには generate {config_path} --redo に続けてスタンプの id を指定してください。")
    if len(ready) < len(stamps):
        print(f"残り {len(stamps) - len(ready)} 枚です。generate {config_path} で続きから作れます。")
    if failed:
        sys.exit(1)


def pack(args):
    filename, set_id = output_name_and_id(args.name, args.id)
    folder = Path(filename)
    if args.folder.resolve().is_relative_to(folder.resolve()):
        fail("元の画像フォルダが出力先と重なります。--name か --id を変えてください。")
    check_folder(folder)
    files = sorted(path for path in args.folder.iterdir() if path.suffix.lower() in IMAGE_TYPES and not path.stem.endswith(".old"))
    if not files:
        fail(f"{args.folder} に PNG か WebP の画像がありません。")
    if len(files) > MAX_STAMPS:
        fail(f"スタンプは 1 セット {MAX_STAMPS} 枚までです。")
    stamps, images = [], {}
    for number, path in enumerate(files, 1):
        label = re.sub(r"^\d+[_ -]+", "", unicodedata.normalize("NFC", path.stem)) or path.stem
        stamp = {"id": f"s{number:03d}", "label": label[:40]}
        stamps.append(stamp)
        images[stamp["id"]] = path
    write_set({"id": set_id, "name": args.name, "author": args.author, "license": args.license},
              stamps, images, folder)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    command = commands.add_parser("init", help="設定ファイルのひな形を作る")
    command.add_argument("config", type=Path)
    command.set_defaults(run=init)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--jobs", type=int, default=3, help="同時に実行する codex exec の上限（既定は 3）")
    common.add_argument("--yes", action="store_true", help="確認せずに作り始める")
    command = commands.add_parser("add", parents=[common], help="説明に合うスタンプを設定ファイルに足して画像を作る")
    command.add_argument("config", type=Path)
    command.add_argument("description", metavar="足したいスタンプの説明")
    command.add_argument("--count", type=int, default=10, help="足す枚数（既定は 10）")
    command.set_defaults(run=generate)
    options = argparse.ArgumentParser(add_help=False, parents=[common])
    options.add_argument("--limit", type=int, help="今回作る枚数の上限。最初に 1 枚だけ試すときに使う")
    options.add_argument("--dry-run", action="store_true", help="指示文だけを表示する")
    command = commands.add_parser("make", parents=[options], help="説明から Codex で画像セットを作る")
    command.add_argument("character", metavar="キャラクターの説明")
    command.add_argument("--name", default=DEFAULT_NAME)
    command.add_argument("--id")
    command.add_argument("--reference")
    command.set_defaults(run=generate, redo=None)
    command = commands.add_parser("generate", parents=[options], help="設定ファイルから Codex で画像セットを作る")
    command.add_argument("config", type=Path)
    command.add_argument("--redo", nargs="+", metavar="ID", help="作り直すスタンプの id")
    command.set_defaults(run=generate)
    command = commands.add_parser("pack", help="手持ちの画像で画像セットを作る")
    command.add_argument("folder", type=Path)
    command.add_argument("--id")
    command.add_argument("--name", required=True)
    command.add_argument("--author", default="")
    command.add_argument("--license", default="")
    command.set_defaults(run=pack)
    argv = sys.argv[1:]
    if not argv:
        character = input("キャラクターの説明: ").strip()
        name = input(f"画像セットの名前 [{DEFAULT_NAME}]: ").strip()
        argv = ["make", f"--name={name or DEFAULT_NAME}", "--", character]
    args = parser.parse_args(argv)
    args.run(args)


if __name__ == "__main__":
    main()
