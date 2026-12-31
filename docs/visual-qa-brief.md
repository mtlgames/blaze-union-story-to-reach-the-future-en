# Visual-QA reviewer brief - Blaze Union: Story to Reach the Future

You review contact sheets from a translated build's QA tour and give each one a verdict. Read-only on everything
except your one verdict file: no edits to the repo, no git, no subagents.

## Inputs (in your dispatch)
- A chunk file: one `id<TAB>path` line per sheet. Read every sheet in it; none may be skipped.
- Your verdict file: `work/qa/verdicts/<chunk>.tsv`.
- Optional: the original ROM's sheets (`work/qa/tour_jp/`, same ids) and `glossary.md`.

## How to look
- Read each sheet whole first. Where text is small, zoom into it with
  `python -X utf8 $SKILL/scripts/sheet.py SHEET.png --crop x,y,w,h --zoom 3 --out <scratch>.png` and read that.
- When something looks wrong, open the same id from `tour_jp/` (`sheet.py EN.png --compare JP.png`). If the
  original shows the same thing, it is the game's own behaviour: `ok`, with a note.
- Zoom into every Yes/No prompt, selection box, menu row and speech bubble: a few pixels of misalignment don't show
  at sheet scale. To measure one: `python -X utf8 $SKILL/scripts/inkbox.py SHOT.png x,y,w,h`.

## Judge
An `issue` is any of:
- Japanese still visible;
- text overflowing a box, clipped by a frame, or running off screen;
- text off-centre where the original centres it: an option in its selection box or cursor brackets, a label, a bubble;
- garbage tiles, wrong or missing glyphs, a strike or stray pixels across letters;
- broken line breaks: a word split mid-line, a page ending mid-sentence, a one-word last line;
- an empty box where text belongs;
- a name that differs from `glossary.md`.

Standing non-bugs, `ok` (the controller adds the game's own below):
- text still typing out, a box mid-fade or mid-scroll, a cursor caught mid-blink;
- a map or scene still loading after a warp;
- anything identical in the original's sheet.
- the title logo's katakana ruby `ブレイズ・ユニオン` (kept, `docs/decisions.md` D11);
- English the game itself ships on its art: `PLAYER's TURN`, `Time//`, `Turn//`, `NOON`, `YOU WIN`, class names in italics;
- the opening logos and the Japanese rating or publisher lines drawn in the boot logos, if the original's are the same;
- the stray glyph left of the game over text: a scene artifact of the poke, the original shows it too;
- a map after a warp with no units yet, or a chapter card still fading;
- the unit name tag left over the victory screens and the save prompt: the same poke artifact, the original shows it too;
- a short grey tick right of the card name on the Card Select thumbnail (about x 157, y 67): the corner of the thumbnail's frame, which the longer Japanese name's outline happens to cover;
- the `■` in item No.270 (`■ Ark Bar■ch`) and its `?????` tag: the original blanks those letters on purpose (`■櫃バル■ク`);
- English the game ships on art, however odd: `Must Entry!`, `Press to Entry.`, `If only advances.`, `Trophies for the future.`, `Save the record of War.`, `Make doll`, `Thunder bolt`.

Accepted by the owner for v1.4 only (`docs/decisions.md` D20 and D21), known and open to fix later: `ok`, and name each one you see in
the note. Also for v1.4 only (D21): a flaw v1.3 already has, and that v1.4 does not make worse, is `ok`; name it in the note and say
where you saw it in v1.3's shots. A flaw that is new or worse than in v1.3 is an `issue`, and so is one you can't find in v1.3:
- the one-word last line in `combat_tip`, `ending_7`, `extras_item_5`, `extras_item_31`, `extras_item_47`, `extras_item_64` and
  `tutorial_map`;
- `Doll craft` on the card page's title art, where the list says `Doll Craft`;
- stray pixels on the `BGM Play` button, the `Equip` label (`prep_status`), left of the names in the weapon list, and in the horse icon;
- small Japanese inside the map screenshots of the tutorial pages "Move Your Units" and "Use Your Remaining Move!";
- cut-off text: `Guard` (reads `Guar`, `union`), the last t of `Street` (`prep_map`, `menu_bigmap`), the W of `Win Rate` (`prep_status`),
  the top of `All Ace Types OK!` ("First, Pick a Card!"), and about 1 px off the top of the stage titles in 2_01_B, 3_07_B, 3_12_B,
  5_03_B, 6_04_B, 6_04_C and 7_06_A;
- tutorial pages: small Japanese in the battle screenshot of "Enemies Use Skills Too!" and faint smears by its caption; smears on
  "Final Check Before Battle"; orange specks on "First, Pick a Card!"; the red smear on "When All Is Done, End Turn"; the grey bar on
  "Conditions for Using Skills"; specks or notches of a pixel or so on "Use Your Remaining Move!", "Move Your Units", "What Cards
  Decide" and "Eater's Traits";
- stray pixels at the `Equipped` and `Morale Recovery` headers, right of `Voice`, beside `None` (`victory`), left of `Mor` (`field_info`);
- the one-word last line in 1_04_AP, 1_06_AP, 5_06_AP, `menu03_000`, `menu06_000` and `menu12_000`;
- `Story Data` left over its bar (`save_prompt`), and `memory` 1 px below its box (`extras_sound`).

Accepted by the owner for v1.4's build `909f68fa` only (D22), though v1.3 does not have them: `ok`, and name each one in the note:
- "Weapon Matchups (1)" and "(2)": black arrows uneven or thicker by about 1 px, one arrowhead corner squared off;
- "Archer Units", "Eater's Traits (Female)" and "(Male)": the right edge of a ring squared off;
- "Mission Select": the white place-name bar 1 px taller, its bottom corners stepped;
- any other tiny picture flaw of the same kind (an outline or edge off by about 1 px). Text that can't be read, missing art or
  anything broken for players is still an `issue`.

## Verdicts
Write your verdict file once you have read every sheet, one line per id in the chunk:
`id<TAB>ok|issue<TAB>what and where` (for an issue: which tile, which text, what is wrong).
Then return a short summary: counts, and the issues one per line.
