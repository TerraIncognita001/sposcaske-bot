# Version history (newest first)

The system is taken from the warehouse `ww2-bot` (Andrii, 2026-11-13: 'візьми з ww2-bot систему версій vx.xx і
запровадь сюди теж'). The rules are in `CLAUDE.md` ("Versions"). One line per version: `- vX.YY = WHAT IN CAPITALS,
Andrii, date ('his words'): what changed, the numbers, why`. Search here before changing a behaviour: it may have been
tried and rolled back.

- v1.35 = THE FIRE RISES FROM BELOW, Andrii, Dec 25 2026 ('Переверни вогонь'). `render.fire_frame` had the height scale
  upside down (1 at the top), so in the demo of Nov 30 and in v1.34 the flames fell from the top and hid the face. Now
  they rise from the bottom and the face stays visible: light added to the top third 15, to the bottom third 126 (of 255).
  One video went out with the fire of v1.34 (Dec 26 15:00).
- v1.34 = SPECIAL EFFECTS IN EVERY VIDEO, Andrii, Dec 25 2026 ('Викочуй спецефекти'; asked for on Nov 30: 'більше
  спецефектів на відео!', then 'коли появляється червоний напис добав якийсь звук. на сам напис теж наклади якийсь
  ефект потертості. також покращ ефект цього спалаху вогню та звуковий ефект під час нього'). `render.py`: class `FX` =
  a punch-in of 7 % for 0.35 s and a shake under the red word; an RGB-split glitch with a whoosh on each turn of the
  story (at least 3 s apart); a light pulse on the accent lines; old-film scratches (14 % of frames). `title_hit` = a
  boom with a metallic ring as the red word lands (+6 dB over the voice); the red word looks worn (holes, scratches,
  uneven ink); `fire_frame` + `fire_burst` = a real fire burst of 0.55 s with its own sound instead of the 0.22 s
  orange wash. All numbers are in `format.json` "fx", "title_word.worn", "burn.fire"; `"fx": {"enabled": false}` turns
  the moving effects and their sounds off. The effects are ours, not measured on the reference: compare 'stayed' and
  the average % viewed of the videos from Dec 26 15:00 on with the ones before.
- NOTE on v1.33: two different changes went out under this one number on Dec 24-25, from two sessions: '23 more painters
  of the dark' (commit cdbe037) and 'the picture is the work's own' (commit bcfe95c). Both are live; the branch
  sposcaske-v1.33 points at the second and holds both. Before a push: `git fetch`, then take the number after main's newest.
- v1.33 = 23 MORE PAINTERS OF THE DARK, Andrii, Dec 24 2026 ('Розшир список'). Why: the scouts of Dec 18 and 21 gave
  2 topics each, 33 of the 167 topics are Caravaggio's and 28 Goya's. `topics.MASTER_LISTS` has 36 painters (was 13):
  + Wright of Derby, Fuseli, Munch, Artemisia and Orazio Gentileschi, John Martin, Durer, Holbein, Grunewald, La Tour,
  Rosa, Giordano, Delaroche, Cabanel, Moreau, Ensor, Waterhouse, De Morgan, Vereshchagin, Ge, Surikov, Perov, Kramskoi.
  Most painters have no 'List of works' article, so `list_candidates` also reads 'Category:Paintings by X'. Each was
  checked on the runner against the real Wikipedia (run 51555513550): at least one new article passes the filter
  (Munch 11, Artemisia 7, Martin 5, Wright 4). NOT added: Rembrandt, Rubens, Titian, Velazquez, El Greco, Friedrich,
  Bruegel (Andrii took them out in v1.28 as calm); Redon, Rops, Reni, Honthorst, Zurbaran, Baldung (nothing left there).
- v1.33 = THE PICTURE IS THE WORK'S OWN, Andrii, Dec 25 2026 ('Додай перевірку картинки'): `sources.work_image`
  reads Wikidata P18 of the article's item; when it differs from the article's page image, P18 wins. Used by
  `topics.judge` (the picture judged, checked for licence and size and cached) and by `topics.cache_fill` (a topic
  with no cache; a cache made before v1.33 is checked once and cached again if wrong; the backlog's "picture" follows).
  Why: on Dec 15 the topic Asmodea came with Atropos' picture (the night writer fixed it by hand). Tested: Asmodea
  Q959628 -> 'Vision fantástica o Asmodea (Goya).jpg'; Millais' Princes in the Tower unchanged.
- v1.32 = THE CACHE IS A SMALL JPEG, Andrii, Dec 24 2026 (the fix of v1.31, his 'так, кешуй'): the first cache
  (run 51554842822) kept Millais' Princes in the Tower as Commons sent it, a 12 MB PNG of 1830x3037; `cache_put` now
  saves every picture as a JPEG of at most 1600 px wide (quality 90; the Princes file is now 1 MB), an oversized old file
  is cached again, and a topic on hold (Tartini, John Dee) gets no cache. Note: the 12 MB PNG stays in git history.
- v1.31 = THE SCOUT CACHES FACTS AND PICTURES; STOCK 3 DAYS; THE DAILY CYCLE, Andrii, Dec 24 2026 ('Так, кешуй
  факти й картинки при scout. хочу щоб ти кожного дня писав нові відео, впускав нові відео та мав запас як мінімум на 3
  дня. раз на 3 дня переглядай перфоменс відео та адаптовуйся ... створи щоденне завдання щоб бот не зупинявся').
  `topics.judge` keeps the picture at 1600 px (was 1280) and, for a topic of 6+, writes `data/cache/<id>/facts.json`
  + `lead.jpg`; at the end of every scout `topics.cache_fill` caches each topic of 6+ that has none and removes the
  cache of used topics (`--cache` does only that). `tools/night_writer.py brief` reads the cache first and asks
  Wikimedia only for a topic with no cache. Why: from Dec 15 Wikimedia answered 429 to the night writer's cloud almost
  every night (briefs on the 3rd try, Delaroche/Millais blocked four nights). The stock wanted is 6 scripts (3 days,
  was 4). `docs/NIGHT_WRITER.md` 2a: every run fills empty slots (Andrii's standing permission), starts the scout
  when fewer than 6 topics wait, and every third day writes `data/review.md` from the statistics and writes by it.
- v1.30 = A FREE PORTRAIT FOR ONE-NAME PAINTERS, Andrii, Dec 4 2026 ('1. Так'): `sources.free_portrait(name, qid)`
  also tries the person's Wikidata English label and aliases and accepts a file named exactly after the person. Why:
  on Dec 3 the dry run of Saint Francis fell, Wikidata's 'Uffizi Giotto.jpg' is CC BY-SA 3.0 and the v1.24 search for
  'Giotto' found nothing; now Giotto -> 'Giotto di Bondone.jpg', Titian, Raphael and Caravaggio get portraits too
  (Watteau and Gérôme as before).
- NOTE on v1.26 (Andrii, Dec 4: '2. Так'): two different changes went out under this one number on Nov 29-30, from
  two sessions at the same time: 'topics of 6 and more' and 'the audit against the reference'. Both are live; the
  branch sposcaske-v1.26 points at the audit. The numbering goes on from v1.27.
- v1.29 = THE SCOUT REMEMBERS WHAT IT REFUSED, Andrii, Nov 30 2026 ('так, роби запам'ятовування відхилених тем').
  Why: Gemini kept proposing topics refused before judging (Isabella and the Pot of Basil, 432 px, came in three
  scouts running; What Is Truth? twice), each taking a place of the 10-20 candidates. Now a refusal of the topic itself
  (a small or unfree picture, a stub) goes to `data/backlog.json` "rejected" with its reason and date; those titles
  join the scout prompt's AVOID list and are skipped from the masters' lists too. A passing failure (Gemini busy, a
  download, an unknown licence, a Wikipedia answer with no facts) is not remembered. Tested on a copy of the backlog.

- v1.28 = ONLY THE MASTERS OF THE DARK, Andrii, Nov 30 2026 ('Так'). Why: the v1.27 test (run 46408402092) judged
  real paintings from the lists at last, but calm ones: Monet's Water Lilies 1, Truth, Time and History 3, Bruegel's
  Conversion of Paul 4. `topics.MASTER_LISTS` keeps 13 painters of the dark (Caravaggio, Ribera, Goya, Bosch, Repin,
  Vrubel, Bocklin, von Stuck, Gerome, Delacroix, Gericault, Dore, Blake); Rembrandt, Rubens, Titian, Velazquez, El
  Greco, Friedrich, Bruegel, Courbet and the rest are out. An article linked from two lists is taken once (the same
  Dutch still-life article came twice).

- v1.27 = THE MASTERS' LISTS, CHECKED BEFORE THE JUDGE, Andrii, Nov 30 2026 ('Так'). Why: the first scout of v1.26
  (run 46383755653) took all 10 list candidates from one list (El Greco) and all 10 were refused before judging:
  seven stubs (4-7 fact sentences), a film ('El Greco (1966 film)'), a city ('Barcelona'), a small picture. Now
  `topics.list_candidates` takes at most 2 a list (so 5+ masters a scout) and checks each link on Wikipedia first, with
  no Gemini request: article 6000+ bytes, a category of paintings / prints / drawings / sculptures, a lead picture of
  1800+ px; '(film)', '(novel)' and the like are skipped. Tested on a mocked Wikipedia (the film, the city and the
  stubs fall out). The Gemini half gave three topics of 7 that day.

- v1.26 = TOPICS OF 6 AND MORE, CANDIDATES FROM THE MASTERS' LISTS OF WORKS, Andrii, Nov 29 2026 (Р29: 'так, роби
  (в)'). Why: on Nov 29 no topic of 7+ was left and no ready script; two scouts that day (40 Gemini candidates)
  gave one topic of 7+. (a) `writer.MAKE` = 6 (was 7): six judged topics of 6 came at once (Rembrandt's Man with the
  Golden Helmet and Raising of Lazarus, Repin's They Did Not Expect Him, El Greco's Nino de Guevara, Stuck's
  self-portrait, Der Erlkonig). (b) `topics.py --scout N`: half the candidates from Gemini as before, half from the
  links of 26 Wikipedia lists of works of the great masters (Caravaggio, Rembrandt, Goya, Bosch, Durer, Repin,
  Ribera, Zurbaran, Velazquez, El Greco, Waterhouse, Bouguereau, Gerome, Bocklin, Rubens, Titian, Friedrich,
  Bruegel, de La Tour, Moreau, Vrubel, Dore, Blake, Courbet, Gericault, Delacroix) not yet on the backlog; the judge
  scores them with the picture as before. The judge's scale is unchanged.

- v1.26 = THE AUDIT AGAINST THE REFERENCE: A REAL MUSIC BED, BEAT ACCENTS, A REVEAL SWELL, THE DETAIL ON FRAME 0, A
  SHORTER PORTRAIT, Andrii, Nov 29-30 2026 ('Роби звірку і бери зміни які вважаєш за правильні'; after the test
  render: 'Так, викочуй v1.26 в main'): (1) `assets/music` = three CC0 dark ambient tracks from FreePD (archive.org
  mirror; `assets/music/LICENSES.md`), picked by the reference's measured bed (centroid 551 / 969 / 904 Hz against
  530-980, no beat, 3-4.5 dB dynamics); they replace the synthesized hum. (2) `render.build_audio`: a soft low hit on
  every change of beat after the ident (at most one per 5 s, 8 dB under the voice; reference v4: 16 hits in 114 s),
  and a 1.6 s riser into the flip / reveal line (reference v5). (3) `format.json` camera.static_until_voice = false
  and `render.Camera.path` starts the drift at 0 s: the opening frame moves under the opening sound (motion over
  0-1.5 s 0.81 -> 5.42). (4) `director.py`: every form with a `home` opens on it, and the hook's first crop is the
  home (Jerome opened on the Virgin while the hook spoke of John's stare). (5) camera.portrait_max_s = 2.2: the
  painter's card 3.2 -> 2.2 s ('painted by X in YEAR' loses 10-26 % of viewers in data/stats.json). Test (branch
  test-v1.26, run 46322780413): Jerome 12/12, 55.2 s, -16.0 LUFS, 23/23 named things in frame. Not changed on
  purpose: captions (v1.22), the voice, the letterbox, and nothing of the channel's wording or sounds.
- v1.25 = A MANUAL SCOUT SAVES ITS TOPICS TO MAIN, Andrii, Nov 29 2026 ('1. Так, запускай 2. Так'): the step
  'save state' of `.github/workflows/video.yml` now runs for MODE=scout too, so `data/backlog.json` from a manual
  scout is committed to `main`. Before, only the scheduled Sunday scout saved it; a manual one went only to the
  `preview` branch, and the next dry run overwrote it there (Nov 19, Nov 24: the list was copied by hand).
- v1.24 = HOLD FROM 30 S, THE TITLE IN THE IDENT, A FREE PORTRAIT, Andrii, Nov 27 2026 ('1. Так 2. Так 5. Роби'):
  (1) `bot.py` length check takes the form's own minimum when lower: `format.json` length.forms.hold = 70-115 words,
  30-50 s (v1.22 set the hold at 30-45 s, but the check stayed 45 s for every form: Tanner failed at 42.8 s). Other
  forms keep 45 s. (2) `director.py` (build and build_lock): a word of the painting's title spoken in the ident line
  ('This is Lucifer, ...') is shown by the whole picture or the card, so a LOOK word that is also a title word no
  longer fails 'every named thing is in the frame' (Vrubel, Magdalene, Knight, Circe, David lost runs to it).
  (3) `sources.free_portrait`: when the Wikidata photo of the painter is not public domain / CC0 (Watteau: CC BY-SA 4.0,
  run 45960789922 fell), a public-domain portrait OF him is taken from Commons ('Rosalba Carriera Portrait Antoine
  Watteau'); a picture BY him or of a namesake is refused.
- v1.23 = THE MUSIC BED IS AS LONG AS THE VOICE, Andrii, Nov 26 2026 ('так, виправ збій звуку'). Why: the render of
  The Annunciation (run 45897205675) fell in `render.build_audio`: 'operands could not be broadcast ... (2090105,)
  (2090104,)'. There is no music library (`assets/music` is empty), so the bed is `humming_bed(n / SR)`, and
  int(n / SR * SR) is n - 1 for some lengths (2090105 -> 2090104: reproduced). The same script passed on the next
  run (a slightly different length). Now the bed is padded to the voice's length. A failure cost one of the slot's
  four tries.

- v1.22 = THE NEW LOOK: CAPTIONS UNDER THE PICTURE, THE DETAIL ON FRAME 0, PLAIN TITLES, Andrii, Nov 24 2026 ('так,
  викочуй v1.22 в main, відтепер всі відео мають так виглядати'). From his three tips ('Приберіть хештеги з назв ...
  Поверніть стиль ранніх назв (коротке речення без великих літер) ... На 1-й секунді показуйте деталь ... субтитри
  зробіть у 2 рази більшими'), then on demo 1 ('зроби субтитри ще трішечки більшими і постав зразу під фото').
  (1) CAPTIONS x2.3 (`format.json captions.boxed.scale`), on the black right under the picture (`place:
  under_stage`, gap 0.02 of the stage), wrapped by width (90 % of the frame): before x1 at 0.863 of the picture.
  Demo 1 (x2 at 0.40 of the picture) covered the faces in the close-ups. (2) NO FADE from black (`timing.fade_in_s`
  0.5 -> 0): the first frame is the detail. (3) TITLES: one short sentence in sentence case, at most 45 characters,
  no word in capitals, no '...', no hashtags (`script_check.title_faults`, `prompts/writer.txt` 7a); `#history #art`
  go to the end of the description; `bot.clean_title` turns a ready v1.18 title into sentence case (names keep
  their capital). Why: our best titles were plain sentences ('The eyes of Lucifer that never close' 1247 views, 'The
  pope who called his own portrait too true' 704); the v1.18 titles (CAPS word, '...', #history) held 127-271.
  (4) HOLD 30-45 s: 70-115 words for a new script (a ready one of v1.19-v1.21 keeps up to 130); H9 may loop back
  into the hook instead of asking. (5) The painter's line in hold is shown by his portrait. Demo (branch
  demo-v1.22, dry runs 45464008667, 45467358871): David with the Head of Goliath, 47.3 s, 12 of 12, 25 of 25 in
  frame; its script goes to the ready ones (the night writer's own David failed the camera audit twice on Nov 24).

- v1.21 = A RETIRED GEMINI MODEL OUT OF THE LIST, Andrii, Nov 22 2026 ('так, прибери закриту модель'). Why: the Sunday
  scout of Nov 22 (run 45026457282) used up the day's quota of the three live models (a manual scout ran the evening
  before) and the last fallback, `gemini-2.5-flash`, answered 404 'This model ... is no longer available to new
  users'. `writer.MODELS` = gemini-3.5-flash, gemini-flash-latest, gemini-3.1-flash-lite.

- v1.20 = THE NAMES ARE SAID RIGHT, Andrii, Nov 22 2026 ('так, виправ вимову'). Why: the voice samples of Nov 21
  (work/voices, faster-whisper) heard the painter of Lucifer as 'ess-aitch-took': the script's respelling 'Shtook' is
  read by Kokoro's espeak letter by letter. The phonemes of EVERY respelling in scripts/ were then checked (Nov 22):
  also 'FEW-zeh-lee' (Fuseli, published) -> 'eff-ee-double-you ...', 'DAN-teh-veel' (Ambassadors) -> 'dee-ay-en ...',
  'Dyoo-rer' (Durer, two videos) and 'Meh-dyoo-sa' -> 'die-oo', 'Geh' (Nikolai Ge) -> 'jay'. Now `render.speakable`
  fixes a respelling before the voice: capital stress -> lower case, 'Sh' + consonant -> 'Sch', 'yoo' / 'yu' after a
  consonant -> 'ew', a 'g' before e / i / y at a syllable start -> 'gh'. Checked: all 58 respellings now give the
  intended phonemes (only 'sway-nyo' of a demo stays 'nai-oh'). `prompts/writer.txt` section 7 tells the writers the
  same. The captions do not change (they show the real name).

- v1.19 = THE HOLD FORM (RETENTION), Andrii, Nov 21 2026 ('перебудуй сценарій. проаналізуй які прийоми для утримання
  аудиторії можна використати та застосуй це', then on the demo: 'так, викочуй hold в main'). Why, from our own 14
  videos (data/lessons.md): viewers leave in the hook at 3-6 s (15-49 %: long hooks of 12-18 words, vague 'may hide
  something', the camera gliding out to the whole dark picture: Lucifer -36 % at 4.2 s) and on the ident line
  'painted by X in YEAR' at 10-13 s (7-27 %, in EVERY video). A new form `hold` (`prompts/writer.txt` 3h,
  `script_check.check_hold`, slots H1-H9): a hook of 5-12 words ending on the punch word, NO ident in the first three
  sentences (the painter comes later as a fact, his portrait on his name: `director.build`), a camera tour of new
  things every 2-3 s, a second question in the middle and a re-hook ('The answer is ...'), 3+ facts, a flip, a last
  question that ends on the detail (the frame the video opened on: it loops). The video opens on the face
  ("home"), the hook stays on the face (no glide out), the red word lands on the face. 80-130 words, 40-55 s.
  THE ALTERNATION is now twist <-> hold (`writer.form_of`, `form_class`): hold takes the place of the original forms
  (riddle, emotion, scene stay valid for the ready scripts and can be given by hand). Demo (branch demo-lucifer-v2,
  dry run 44844945108): Lucifer in hold, 51.5 s, 12 of 12 checks, 19 of 19 named things in frame. `writer.assemble`
  finds the year anywhere when the first two sentences have none.

- v1.18 = THE TITLE FOLLOWS THE FORM, Andrii, Nov 18 2026 (the title patterns of 100 videos of the niche, 11.7M views;
  'так, роби'). Our own numbers agree: the two best titles are 'The <noun> who / that <did something>' (Lucifer 1235
  views, Innocent X 683), but a description in that shape held nothing ('The owl that hands Goya his pen' 51). Now
  `prompts/writer.txt` 7a and `script_check.title_faults`: twist -> 'He did X... and found Y' (the ellipsis is the
  turn); riddle, investigation -> 'Why ...?'; emotion, scene -> 'The <noun> Who / That <action>'; legend -> either of the
  last two kinds; Title Case, one key word in CAPITALS, at most 70 characters, then '#history' (+ '#art'), 100 in all.
  Refused at `night_writer save` and given back to Gemini as a failure. `stats_now.features` records
  `title_pattern` (why / action / who / other) and `learn.py` compares it. Retitled the two ready scripts not yet
  uploaded: Young Martyr 'Why Are This Sleeping Girl's Hands TIED? #history #art', John Dee 'He Tried to Talk to
  Angels... and Lost EVERYTHING #history #art'. Uploaded videos keep their titles.

- v1.17 = A SECOND ARTICLE FOR THE FACTS, Andrii, Nov 17 2026 ('доповни факти Йова статтею про Траверсі'). Why: the
  topic's article (Job's wife) never names the painter, so the ident had no source. A topic may now list
  "more_wikipedia" (`data/backlog.json`); `writer.topic_facts` appends their sentences up to the references, each
  marked "[<article>] ", and `assemble` links such a fact to its own article. Without the topic's own article
  (Wikipedia 429) nothing is appended, so the brief refuses instead of writing on the painter's facts alone (seen
  once while testing). Job's topic: + "Gaspare Traversi" (fact: "Traversi's early works ... Job Derided (National
  Museum in Warsaw)"). Also: `writer.recent` skips the demo scripts (the twist demo had put its own punch into AVOID).
  The Job twist script is written on these facts (ident: "This is Job Derided, painted by Gaspare Traversi, an Italian
  Rococo painter.").

- v1.16 = TWIST AND THE ORIGINAL FORM ALTERNATE, A PHRASE IN ONE BREATH, Andrii, Nov 17 2026 ('друге дно мені
  сподобалось найбільше, чергуй його з оригінальним форматом раз через раз. акуратніше з тим як в озвучці ставляться
  паузи, бо деколи вони не дуже вчасно'). (1) `writer.next_class`: the next video is the opposite class of the last
  published artwork video in `data/slots.json` (twist <-> original = the judge's riddle, emotion or scene);
  `next_topic` takes the best ready script of that class first; `writer.write_class` / `form_of`: the writer writes
  the class the stock of ready scripts lacks (a tie: the class the next video needs). Investigation (v1.15) stays a
  valid form, out of the alternation; legend for stories as before. (2) `render.speak_lines`: one synthesis per
  PHRASE, not per caption line. Measured on the twist demo (run 44011740629): 4 phrases were broken by a caption line
  and got a 0.22 s pause and a falling tone in the middle ('she asked if he / still held fast to his integrity.',
  'The scholar Ilana Pardes calls / her a victim ...'). Now caption lines are joined until one ends in , . ; : ? ! (or
  a meaning pause / a new beat starts), spoken once, and cut back into the lines at the quietest 20 ms between words
  near the letter estimate (+-0.3 s); inside the phrase the pause is 0.

- v1.15 = TWO LEAN FORMS, NO WATER, THE FORM OF THE DAY, Andrii, Nov 17 2026 ('сценарій ніби повний води та ні до
  чого не веде' ... 'так і зроби'). Why: the scripts repeated the hook instead of answering it; of Medusa's 30
  sentences about 12 only guessed ('As if', 'Maybe it begins with ... then ... eventually ...', three-beat lines,
  'Imagine ... Would you ...?') and there was one fact sentence in the whole video. The best kept videos so far are
  the short ones (Daniel 55 s: 95 % viewed; the violin: 87 %). New in `prompts/writer.txt` 3e/3f and
  `tools/script_check.py` `check_lean`: INVESTIGATION (120-190 words, I1-I9: hook, ident, the case as a question,
  'The first / second / third clue is ...' each with a fact, 'The answer is ...', 'But there's one more thing.' + a
  last fact, 'So ...?') and TWIST (110-180 words, T1-T9: hook, ident, 'For centuries, / Most people' the usual
  reading, 'And the picture seems to agree.', the turn, 'According to <source>,' the fact that turns it over,
  '<She> isn't ... <She's> ...', 'So ...?'). NO WATER (3x), checked: at most one guessing sentence, no three-beat
  lines and no 'Imagine', at least 4 (investigation) or 3 (twist) FACT sentences with a source, the hook is answered.
  `writer.form_of`: KIND artwork alternates investigation (even calendar days, UTC) and twist (odd days), whatever
  the judge proposed, so `learn.py` (it already counts "form") compares them; KIND story stays legend. The director
  shoots the new slots with the riddle's mechanism (`LEGACY`: a clue like the detail, the answer like the reveal).
  Ready scripts of the old forms are used as they are. Demos (never uploaded, "hold"): `scripts/demo-investigation-
  goya.json` (the same picture as the riddle of Nov 18, before/after) and `scripts/demo-twist-job.json`.

- v1.14 = ONLY THE PLACE OF THE PEAK IS LOWERED, Andrii, Nov 16 2026 ('так! перезніми Сон розуму'). Why: v1.13 lowered the
  WHOLE track when the true peak was over -0.5 dBFS, and the encoder often overshot again, so the next pass lowered
  it more: Ambassadors (Nov 15) -0.1 -> +0.6 dBFS -> 2.5 dB down = -18.5 LUFS; Goya's Sleep of Reason (Nov 16, a
  10-point topic) 1.2 dB down = -17.2 LUFS. Both failed the loudness check (-16 +-1), the night writer's scripts were
  thrown away, Gemini wrote Ambassadors and could not write Goya at all (4 drafts refused). Medusa passed at -16.7.
  Measured on a dry-run file: the loudest sample sits in the opening sound (0.09 s, -1.2 dBFS) and the body comes
  within 0.2 dB of it (13.2 s). Now `render.py` finds WHERE the peak is (the track decoded 4x oversampled): a peak in
  the opening sound lowers the opening sound as a whole (one gain, still no filter, no limiter); a peak later lowers
  0.2 s around it (a Hann dip). Encoded once from `mix.wav`, measured again, up to 6 passes. Test on a real video
  with the peak forced to +0.8 dBFS: -1.0 dBFS after three passes, loudness moved by 0.1 LUFS (v1.13: 1.8 and more).
  The Goya script is back among the ready ones. Dry run 43963259853 on the branch: Goya 12 of 12, -16.1 LUFS, true
  peak -1.1 dBFS after two passes (0.2 s around 13.9 s).

- v1.13 = THE PEAK IS FIXED FROM THE MIX, Andrii, Nov 15 2026 ('1. так'). Why: Medusa (emotion, 114 s) failed both
  dry runs (43691576357, 43692182156) on true peak +0.4 dBFS, every other check passed. `render.py` lowered a track
  peaking at -0.3 dBFS by 0.6 dB, but re-encoded the AAC of the finished file (AAC over AAC), and the second
  generation overshot again. Now the cut is encoded once from `mix.wav` (the video stream copied), aimed at -1.0 dBFS
  true peak, measured again after the encode and repeated up to 3 times while the peak is over -0.5 dBFS. A track
  under -0.5 dBFS is not touched (no change for the videos that passed). The loudness check (-16 LUFS +-1) keeps its
  room: Medusa's cut is about 0.7 dB.

- v1.12 = THE FORM FOLLOWS THE PICTURE, THE FACE LOCK, PAUSES BY MEANING, Andrii, Nov 15 2026. He sent the
  reference's own Fallen Angel (114 s, 6.7M views) to be laid beside the bot's ('різниця величезна ... саме той
  розрив що розділяє між десятьма переглядами і мільйонами'), then, on the seven differences found: 'виправи всі
  недоліки, допиши код щоб бот теж дотримувався цих всіх тонкостей та деталей. дозволяю тобі ставити чи знімати
  заборони. роби 1,2,3 і загалом все, щоб відео згенеровані нашим ботом були максимально схожі на референс'.
  Measured (docs/FORMAT.md section 19): ours 66 s, 155 words, the face in the frame 36 % of the time and first at
  second 22, the tear never large; the reference 114 s, 239 words, frame 0 is the eye, the face 90 % of the time.
  Half of the reference (the moment after, 'imagine ... would you?', the idea about people) had no slot in our form:
  the 13 slots are the skeleton of the 47-second Daniel only.
  (1) FORMS: `prompts/writer.txt` section 3 has four constructions: riddle (the 13 slots), emotion (E1-E19, on v4),
  scene (C1-C13, on v5 Hope), legend (L1-L9, on v3 Tartini); the judge names the form of a new topic, the writer
  chooses for an old one. LIFTED: no adjectives, no fragments, a reading only in the last three sentences, 140
  words at most. `tools/script_check.py check(..., form)` gates the joints of each form (the reference's own text
  passes the emotion gate). A ready script must carry a form: scripts from before are written anew.
  (2) THE FACE LOCK (`director.build_lock`, emotion): the video opens on the face (render: story "open"), holds it,
  breathes between three scales (3.6x, about 4.9x, the detail up to 7x: `zoom.macro`), goes to the detail when it
  is named, glances elsewhere only during the contrast, shows the whole picture only as the ident card. A scene
  opens on its first figure's face.
  (3) PAUSES BY MEANING (`format.json timing.meaning`): 1.25 s before the pivot, 1.0 s before the third question,
  0.9 and 0.55 s between the three beats (each spoken and captioned alone), 0.75 s before the backstory.
  (4) `director.Geo`: the director does the renderer's own framing arithmetic, so a named thing is 'on screen' only
  if the audit would accept it (was by box name: 'Jane', 'throne', 'skull' failed in the render). A script carries
  `lead.aspect`.
  Demo, never uploaded (`scripts/demo-emotion-fallen-angel.json`, run 43657806331): 114.7 s against the reference's
  114, 256 words, 12 of 12 checks, 16 of 16 named things in frame. The Gemini backup with the new prompt (run
  43658419156): chose emotion for Innocent X and fell four times on one joint (relaxed after), wrote a riddle for
  Lady Jane Grey in two drafts; its Ambassadors lost the skull in the last question (fixed: the question goes to
  the thing it names). The form goes into the statistics (`f.form`) and the learning.
  Pushed on his 'п23 так' (the session's safety check had refused the push without it). The demo script was then
  rewritten with the skill `humanizer` on his word (every beat of a three-beat line is a thing seen in the picture, a
  contrast stays only when its 'not' half corrects what the viewer believes, the second marker is cut) and kept as
  the sample of the form ('п24 лишаємо як зразок'); run 43661398282: 114.2 s, 12 of 12.
- v1.11 = THE WRITER ASSEMBLES AGAIN, THE PAINTER'S OWN PORTRAIT, 7 DRY RUNS A NIGHT, Andrii, Nov 14 2026 ('1. Роби
  2. Роби 3. Дозволяй'). Why: the first night of the night writer (Nov 14). (1) `writer.assemble`: the comment
  `# v1.10 ...` stood in the middle of the line and cut off `"pronounce"` and `"meta"`; every script assembled after
  v1.10 (the night writer's `save` and Gemini's `writer.py`) failed in the director with KeyError 'meta'. The two
  keys are back on their own line. (2) `sources.find_portrait(name, work)`: the director passes the painting's
  Wikidata id; a search hit that is the painting's creator (P170) wins over the first hit. 'Diego Velázquez' gave
  an Argentine actor's photo (CC BY 2.0, run 43612356730), now Q297 the painter. Without the id, or when the creator
  is not among the hits, it works as before. (3) `docs/NIGHT_WRITER.md` and the routine's prompt: 7 dry runs a night
  (was 5); the first night ran out at 5 with 2 of 4 scripts (one start went twice, one script failed twice).

- v1.10 = A FIRE EVERY HOUR, COMMENTS AND STATISTICS IN MANUAL RUNS, NO CAMERA TARGET OUTSIDE THE PICTURE, Andrii,
  Nov 14 2026 (Р15: 'Так на всі три'). Why: on Nov 14 GitHub fired none of the scheduled runs (12:05 and 13:05 UTC
  never came; the warehouse ww2-bot knows it: 2 of 9 fires on Nov 6 and 7), so both slots of Nov 15 were filled by
  hand. (a) cron `5 12-23 * * *` (was 12, 13, 20, 21): twelve chances a day instead of four; the gate is unchanged
  (the earliest empty slot 30 minutes to 30 hours ahead, four tries a slot), so a spare fire makes no video: it
  posts the waiting comments and refreshes the statistics, about half a minute. The publish times (15:00 and 02:00
  London) are untouched. (b) the steps 'question comments' and 'statistics and learning' also run in a manual run
  of `main` that uploads or is `stats_only` (they ran only on schedule, so with no scheduled run Daniel and the
  Fallen Angel got no question comment and data/stats.json was never written); comments never come from a run of
  another branch. (c) `writer.camera_faults`: a Gemini draft that holds the form is assembled and given to the
  director at once; a "show" target that is no LOOK name (Lucifer, Nov 14: ' darkness') or anything else the
  director cannot shoot goes back to the model as a failure of that draft instead of costing the topic;
  `writer.target` brings "Man Face" and " eyes" to man_face and eyes. "show" in the ident (S2) is not judged: the
  director reads none there.
- v1.09 = STATISTICS, LEARNING, THE NIGHT WRITER CLAUDE, Andrii, Nov 14 2026 ('P2 Збір статистики ... P2 Самонавчання
  ... P2 Нічний сценарист Claude як основний, Gemini як запасний. Роби ці всі!').
  (1) `stats_now.py` -> `data/stats.json`, in every scheduled run and by the manual input `stats_only`, no Gemini:
  per public video the views, likes, comments (Data API), engaged views, average % viewed, shares, subscribers
  (Analytics; the token has the scope, checked by run 43544715706: Daniel 7 views ten minutes after its first
  minute, analytics rows come 2-3 days later), "stay" = engaged / views, the retention curve and its three steepest
  drops after second 3, each mapped to the caption line spoken then (`bot.py` saves the line times of every upload
  to `data/timeline/<story>.json`), the warehouse's score (stay weighs most), and what the video was made of (hook
  frame as one of 9 fixed names, punch, closer, kind, theme, century, length band, writer, the judge's marks).
  (2) `learn.py` -> `data/learn.json` + `data/lessons.md`: a multiplier 0.5-2.0 for every value of hook frame,
  closer, kind, theme, century, length, writer (mean score of its videos / mean of all; under 3 videos = 1.0); THE
  JUDGE'S SCALE RE-CALIBRATED: each of the six marks weighted 0.5-1.5 by its correlation with our score, a topic's
  total brought back to 1-10. `writer.queue` orders the topics by `learn.priority` (calibrated score x theme x kind),
  the writer's task gets PREFER / AVOID lines. LEARNING SWITCHES ON BY ITSELF AT 8 VIDEOS PUBLIC FOR 3 DAYS (about
  Nov 21); until then learn.json says "on": false and the queue and the prompt are exactly as in v1.08. The
  threshold 7 stays on the judge's own total.
  (3) THE NIGHT WRITER: a Claude cloud routine (rules `docs/NIGHT_WRITER.md`, tools `tools/night_writer.py`: stock,
  brief, crops, save, preview, sheet) keeps 4 ready scripts marked "written_by": "Claude (night writer) ...".
  `bot.py --write` takes the ready script of a topic first (no Gemini request at all: the LOOK is in the script);
  a ready script that fails a check is set aside as `scripts/<id>.failed.json` with the reason and Gemini writes
  that topic in the same run; a topic with no ready script is written by Gemini as before. Why: Gemini's free quota
  was the weak point (one scout run ate a day; three scripts a day never proven), and the first bot-written hook
  gave its detail away. Claude looks at the picture, cuts out every box to check it, and looks at one frame per
  caption line of a dry run before the script counts. The cloud sandbox cannot render (Wikimedia 429), so the
  check is a dry run on GitHub (at most 5 a night, about 20 Actions minutes).
  First night script: Böcklin, Self-Portrait with Death Playing the Fiddle (punch LISTEN, 140 words), dry run
  43544781464 from the work branch: 60.7 s, 12 of 12 checks, 25 of 25 named things in frame.
  Workflow: input `stats_only`; step 'statistics and learning'; state is saved to `main` only by a run of `main`
  (a test run of another branch can no longer write there).
  Pushed on his 'П12 так'; the night writer created on his 'П13 так': the scheduled task
  trig_01WjFPWccHHzWenYrZTT5bqj (every day 07:43 UTC) wakes the standing session session_01DqdGaZ55tVzFcGQiVwjGb8
  (the first try, a fresh session a night, had no repository and wrote nothing).
  First day on `main` (GitHub fired no scheduled run, both slots filled by hand on his 'П14 даю дозвіл'): Böcklin
  by Claude -> BHLGgjy0qs8, 12 of 12; Lucifer by Gemini passed the form on draft 4 and then broke the director
  (a "show" target ' darkness' that is no LOOK name): v1.09 caught it and went on to The Nightmare by Gemini ->
  lFKLVEK27GE, 12 of 12 (v1.08 would have ended the run with an error).
- v1.08 = VIDEOS ARE MADE A DAY AHEAD, Andrii, Nov 14 2026 ('хай тепер за день до пустого слоту бот сам пише та
  випускає відео, загружає як приватне та ставить скеджл на випуск на потрібну годину'). `gate.py`: a run fills the
  earliest empty slot between 30 minutes and 30 HOURS away (was 14 hours); four tries a slot (was two), because a
  slot that failed a day ahead meets the next day's fires again. The cron is unchanged (12:05, 13:05, 20:05, 21:05
  UTC): in the steady state 12:05 makes tomorrow's 15:00 (27 h ahead) and 20:05 makes the 02:00 of the night after
  next (30 h ahead); 13:05 and 21:05 only catch up. So every video lies on the channel, private and scheduled, for
  about a day before it goes public: time for Andrii to look at it. Catch-up on Nov 14: 12:05 -> Nov 15 02:00,
  13:05 -> Nov 15 15:00, 20:05 -> Nov 16 02:00.
- v1.07 = A PRIVATE VIDEO ON THE CHANNEL CAN BE GIVEN ITS PUBLISH MINUTE, Andrii, Nov 14 2026 (his answers to the
  draft: R2 'заплануй його вихід на 1500 сьогодні', R4 'лишити', R5-R7 done by him). `upload.schedule` + workflow
  input `schedule_video`: the Fallen Angel test upload (vquovec65EM) goes public at 15:00 London and holds slot
  E2026-11-14#1, so the bot's own first video is the 02:00 of Nov 15 (made 20:05 UTC). The Nightmare and Medusa are
  back in the queue (`hold` removed).
- v1.06 = A MANUAL RUN MAY NAME ITS OWN PUBLISH MINUTE; THE FIRST PUBLIC VIDEO, Andrii, Nov 14 2026 ('випусти те відео
  яке ми створили як макет сьогодні о 0200, запость як приватне а потім в 0200 переведи його у публічне'; the
  session's safety check stopped the first launch, he answered 'даю дозвіл'). Workflow inputs `publish_at` (UTC) and
  `slot`: with them `upload = slot` skips the gate (which refuses a slot less than 30 minutes away). Run 43541091232:
  Daniel in the Lions' Den, the maket's own story, 57.0 s, 12 of 12 checks, uploaded 01:34 UTC as
  https://youtube.com/shorts/Ym92xlQ5h7M, private, public at 02:00 UTC = slot E2026-11-14#2: the channel's first
  video. The phone of the channel is verified (long uploads "allowed").
- v1.05 = THE SCHEDULE IS ON, Andrii, Nov 14 2026 ('Р1. Увімкнути розклад. Так'): `data/config.json` `"live": true`.
  The first slot is E2026-11-14#1 (15:00 London; the run of 12:05 UTC makes it), then 02:00 and 15:00 every day.
  A topic may carry `"hold"` in `data/backlog.json` and is then skipped by `writer.next_topic`: The Nightmare and
  Medusa (Caravaggio) are on hold until his decision R4. Known gaps at switch-on, all in `docs/tasks.md`: the writer
  has not yet written on a judge's angle, no picture check for nudity, no alarm for an empty slot, the phone of the
  channel is not verified.
- v1.04 = THE CHANNEL IS CONNECTED; UPLOAD AND THE SCHEDULE (SWITCHED OFF UNTIL ANDRII SAYS GO), Andrii, Nov 14 2026
  ('добавив ці секрети'; 'випускатимемо відео 2 рази в день. 1500 за лондоном та 0200 за лондоном'). The secrets
  YT_CLIENT_ID / YT_CLIENT_SECRET / YT_REFRESH_TOKEN were made with the warehouse's OAuth client (its consent screen
  is named "Iron Archive Uploader"; only the owner sees that name) and open the channel **sposcaske (@sposcaske)**,
  id UCNamDfqgZhL8JOaAiCNY_ww, checked by `upload.py --whoami` (run 43537970382; 0 videos; long uploads "eligible" =
  the phone is not verified yet). New: `gate.py` (SLOTS 15:00 and 02:00 London, keys E<date>#1 / #2, a slot is
  filled 30 min to 14 h ahead, two tries; `data/slots.json`), `upload.py` (`upload`: always private, public at the
  slot time through publishAt; the question comment once the video is public; `--pending`), `bot.py --upload
  private|slot` (only a video that passed every check goes up; then `data/used.json` and the slot are recorded;
  a topic that cannot be written is skipped, up to three per run), `data/config.json` `"live": false` = THE SWITCH:
  the scheduled runs do nothing until it is true. Workflow: cron 12:05 / 13:05 UTC (the 15:00 video), 20:05 / 21:05
  (the 02:00 video), Sunday 05:05 (the weekly scout, 20 candidates), manual input `upload` no / private / slot;
  the bot commits its state (`data`, `scripts`) to `main`. Not built yet: thumbnails, stats, learn.py.
- v1.03 = TOPICS ARE FOUND AND JUDGED 1-10; YEARS SPOKEN IN TWO HALVES, Andrii, Nov 14 2026 (after the first video
  the bot made alone: 'те як бот каже рік, треба щоб він казав 18 57 а не 1857. Загалом вибір теми - конкретно ця
  ну зовсім не цікава. проаналізуй ... топ 15 найпопулярніших відео, знайди спільне між ними та напиши для бота
  промпт за яким він шукатиме схожі теми, та те як він характеризуватиме теми, оцінюватиме їх. Добав шкалу від 1 до
  10'). The top 15 took 75 % of the channel's views; what sets them apart, counted on the transcripts: somebody
  watches (9 of 15 against 9 of 43), figures out of darkness (6 against 2), "you" inside the scene (9 against 13),
  a named person's legend (5 against 6), no violence shown (0 against 7): `docs/TOPICS.md`. New: `prompts/scout.txt`
  (where to look and what never worked), `prompts/judge.txt` (six scores: gaze 0-2, darkness and one figure 0-2,
  the flip 0-2, threat without violence 0-2, "you" 0-1, a story with a name 0-1; anchors; disqualifiers; the
  topic's character; THE ANGLE), `topics.py` (scout -> Wikipedia / Commons checks -> the judge with the picture in
  view -> `data/backlog.json` sorted by score). `writer.py` makes only 7+, best first, and gives the judge's ANGLE
  to the script prompt (the Fallen Angel script had picked the hands, the reference's own video the tear and the
  eye). `render.py` `year_words`: 1857 -> "eighteen fifty-seven", 1805 -> "eighteen oh five", 1900 -> "nineteen
  hundred"; the caption keeps the digits. Workflow input `scout`.
- v1.02 = THE BOT WRITES AND SHOOTS BY THE MAKET: WRITER, DIRECTOR, MATERIAL FINDER, ONE VOICE, Andrii, Nov 13-14 2026
  (he sent the five references again: 'ти маєш знайти спільне між всіма 5 референсами та макетом ... записати код
  для бота, щоб всі його відео які він згенерує були максимально схожі до цих референсів', with five points: the
  script and its hook, the effects of the maket (candle flicker, red word, the zoom on what is spoken of, the fire
  flash), the extra material (the author's photo, the score ...), the sound ('дуже важливо щоб на початку всіх
  відео був звук який я тобі скинув') and a chosen voice, the genre). What all five and the maket share, with the
  numbers of the 58 videos: `docs/GENRE.md` (new; also the genre, its topics and the feelings it aims at). ONE
  format for every topic: the maket. New: `prompts/writer.txt` (the 13 slots made universal: S2 "This is <Title>,
  painted by ..." or "In <time>, a <role> named <Name> ..."; hook frames ranked by the views they held; the punch
  word; optional X / M sentences; the evidence pictures) and `prompts/look.txt`; `writer.py` (topic from
  `data/backlog.json`, 20 public-domain seeds -> facts and the lead picture from Wikipedia -> Gemini vision lists
  what is visible with boxes -> the script, gated by `tools/script_check.py`, three rounds -> `scripts/<id>.json`;
  needs the secret GEMINI_API_KEY and has NOT run live yet: no key in this repo); `director.py` (script -> story:
  the hook's jump cuts and glide out to the red word, the card and the portrait in S2, and THE PICTURE-WORD RULE
  as a mechanism: a cue is written for every word that names a thing the camera is not on; shows that hold for
  one line; two short triad sentences share a caption; caption lines of 3-9 words); `sources.py`: `find_portrait`
  (Wikidata P18), `find_commons`, `wikipedia`, a face crop for the portrait card, an evidence picture that cannot
  be found is dropped with its cues. `bot.py`: runs the director on `scripts/<id>.json`, `--write`, and three new
  conformance checks: the first 1.5 s match Andrii's sound in both channels (correlation >= 0.97), the red word,
  the portrait shot. `render.py`: a line may carry its own `names`. `format.json`: `voice.chosen` = Kokoro blend
  am_onyx 0.65 + am_michael 0.35, speed 0.95, 94 Hz, the maket's voice, the only engine in the chain. Workflow:
  inputs `write`, story `_selftest` (the finders against the live APIs: portraits of Cabanel, Tartini, Matejko
  found, the Fallen Angel page gave 20 fact sentences and a public-domain lead picture).
  DRY RUN of `scripts/tartini-devils-trill.json` through the director (run 43527854302): 91.9 s, 220 words, 147 wpm,
  29 camera cues written by the director, picture-word audit 42 of 42, the opening sound 0.995, red word DEVIL, the
  portrait card of Tartini, -16.6 LUFS, true peak -1.0 dBFS, 71 MB; 12 of 12 checks. The run before it failed one
  check (true peak +0.2 dBFS: the shutter click with the voice starting on it overshoots in AAC): the click is 3 dB
  lower now and `render.py` lowers the whole track when the encoded peak is above -0.5 dBFS.
  FIRST VIDEO THE BOT MADE ALONE (Nov 14, after Andrii added the secret GEMINI_API_KEY; runs 43530006181 the
  writer, 43531088580 the final render): topic 1 of the backlog, The Fallen Angel (Cabanel, 1847). Gemini listed 8
  things in the picture with boxes; drafts 1 and 2 broke the form (too few short sentences, a two-sentence detail
  glued to the turn, no triad), draft 3 passed: 128 words, 16 sentences, punch RAGE. The bot found Cabanel's
  self-portrait (Wikidata P18) and a photograph of the Villa Medici (Commons search, CC0). 60.3 s, 132 wpm, audit
  18 of 18, 12 of 12 checks, 28 MB, the bot's own time 108 s. Fixed on the way: the painter's name outside the
  ident asked for the portrait (the rule now lives on the ident line only); multi-word evidence words; a punch
  word written in capitals; the hook opens on a crop; detail zoom capped at 3.6x (5x went soft on the hands); the
  triad's last beat pulls back; the backstory opens on the whole picture; the writer must name its source ("According
  to historical records" got through in this script).
- v1.01 = THE FIRST BOT RUN: DRY RUN IN GITHUB ACTIONS + SEVERAL PICTURES IN ONE VIDEO, Andrii, Nov 13 2026 (he sent
  the reference's video about Tartini's dream, 111 s, nine pictures: 'повністю відтвори це відео за макетом ...
  відтвори це використовуючи драй ран через бота'; 'залиши початок як є' = the approved opening stays). New:
  `.github/workflows/video.yml` (workflow_dispatch: `story`, `dry_run`, `pictures_only`; the video, metadata, report
  and timeline go to the `preview` branch, the log to `logs`, both overwritten, as in ww2-bot); `bot.py` (script gate
  -> pictures -> render -> conformance -> metadata; exit 3 = this story cannot make a good video; no upload yet, it
  refuses to run without --dry-run); `sources.py` (pictures from Wikimedia Commons through Special:FilePath, the
  licence read from the API when it answers and required to be public domain / CC0; a copy in `stories/img/<id>/`
  wins); `requirements.txt` (the versions demo 7 was made with). `render.py`: a cue `"scene": "<picture key>"` cuts
  to another picture of the story, each scene has its own camera, focus boxes (`images.<key>.focus`) and pyramid;
  names in the picture-word audit may be `scene:box`; the encode is capped (`format.json` `encode`: crf 19, 6 Mbit/s)
  so a 110 s video stays under the 100 MB a file the preview branch takes (crf 18 gave 36 MB a minute with the grain).
  `tools/script_check.py`: the ident may say drawn / engraved / carved by. Story `tartini-dream-boilly` (our own
  words in the 13 slots, long form, 217 words; the lead picture is Boilly's lithograph of 1824).
  FIRST DRY RUN (run 43482303137, Nov 13): 4 min 41 s in all, the bot itself 210 s; 91.3 s of video, 146 wpm, six
  pictures fetched by the bot (licences read from Commons: 2 CC0, 4 public domain), picture-word audit 32 of 32,
  -16.0 LUFS, true peak -0.1 dBFS, 69.2 MB; all nine conformance checks passed. The run before it (43481675052,
  `pictures_only`) put the pictures on `preview` so the focus boxes could be marked: Commons answers 429 to the
  cloud sandbox, GitHub's runners get through.
- v1.00 = THE APPROVED MAKET, Andrii, Nov 13 2026 ('Супер! Це буде нашим основним макетом!', after demo 7; the repo
  was created the same hour, first under the working name lore-bot). What it holds: the format measured on the
  reference channel (`docs/FORMAT.md`, `format.json`), the prototype renderer (`render.py`, template "painting"), the
  writer prompt of 13 fixed slots with its gate (`docs/WRITER_PROMPT.md`, `tools/script_check.py`), the build prompt
  (`docs/BUILD_PROMPT.md`), one example story (Daniel in the Lions' Den, Rivière 1872). No channel, no workflow, no
  uploads yet. The seven passes that led to it (each = one demo and Andrii's review, details in FORMAT §16–§18.3):
  (1) first measurement and demo; (2) v1 re-read frame by frame and sound by sound: the opening sound with the voice
  only after it, the giant red hook word, film burn, title card on stars, painter's portrait, white flash; the script
  rebuilt to the reference's construction; (3) vignette, dust, flicker, and the picture–word rule ('зроби щоб фокус
  завжди був на обєкті про якого йдеться в озвучці': `focus_audit` refuses a render that breaks it); (4) Andrii's own
  opening sound file, a lower and rougher voice (F0 109 → 94 Hz), pauses 0.59 s after a sentence, vignette −42 % in
  the corners, a stricter red word; (5) the opening sound in STEREO sample for sample (the mono fold of pass 4 had
  thrown away its width), the red word in Gloock (his pick); (6) the flicker became candlelight from the left ('ніби
  збоку горить свічка'; the colour patches of pass 4 were 'занадто сильним і кольоровим': do not bring them back);
  (7) the candlelight stronger (`overlays.candle.amp` 0.045 → 0.08; 'Виглядає супер'). Mix −16 LUFS, 57.0 s, 148 wpm,
  focus audit 22 of 22.
