import pathlib, sys
sys.path.insert(0, str(next(p / ".claude/skills/genfig" for p in pathlib.Path(__file__).resolve().parents if (p / ".claude/skills/genfig").is_dir())))
from genfig import Canvas
# アプリ → Cognito → Entra ID（SOURCE-PATH-GOAL）
c = Canvas(760, 300)
c.text(380, 52, "Entra ID のユーザーでログイン", scale="title", align="middle")
a = c.node(110, 175, "アプリ", emoji_cp="1f310", w=100, h=70)
cg = c.node(380, 175, "Cognito（Floci）", emoji_cp="2601", w=100, h=70)
el = c.node(650, 175, "Entra ID", emoji_cp="1f3e2", w=100, h=70)
c.link(a, cg)
c.link(cg, el, label="OIDC")
c.save("00-thumbnail.svg")
