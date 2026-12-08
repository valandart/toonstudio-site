# ToonStudio — SITE_PLAN

План новой главной: структура, тексты, образы. Тексты сайта и промпты — на английском, пояснения — по-русски. `index.html` не менялся.

**Проверка по inventory (что можно говорить).** Сверено с `inventory.txt` и `tiers_out.md`:

| Утверждение | Статус | Что делаем |
|---|---|---|
| Холст с нодами, real-time совместная работа, ревизии, Cut out, Animation Studio → Spine (4.2, понижение до 3.8), рескин Spine, Atlas (вариант Mobile ×0.5), Packaging, локали, билд по ссылке, PSD, API-ключи | есть | говорим прямо |
| Discussion pages (пины, approve / request change, внешние ревьюеры только с комментариями), Roadmaps (формы-запросы, оценка, план, Table и Calendar), Workflows, уведомления (email, Slack, Telegram, push) | есть, включается на организацию | говорим |
| ID выдачи, вшитый в каждый экспорт | механизм есть; клиентский интерфейс поиска не подтверждён | говорим только «carries a delivery ID» |
| Хостинг в ЕС (Франция) | есть | говорим |
| «Обучение стиля» | **обучения модели нет**, есть анализ референсов | пишем «learned from your references», не «trained model» |
| «Ничего не уходит в обучение» | верно для самого ToonStudio; условия внешних провайдеров юристом не проверены | пишем только про себя: «ToonStudio trains no models on your work» |
| Git pull request в репозиторий | только GitLab, pull шаблона; push только для исходников компонентов | в заголовки не выносим, одна строка в FAQ |
| Unity | плагин 0.1, бета | только в FAQ с пометкой beta |
| Animated SVG | в inventory не найден | убрать с сайта до подтверждения |
| Виды Board / Matrix / Timeline | нет | не упоминать |
| «300+ presets», «only here / no analogue» | не подтверждено | «a preset library sorted by slot moment» |
| SSO, audit log, SLA, SOC 2 / ISO, приоритет очереди | нет | не упоминать |

---

## 1. Фокус-группа (имитация)

**1. Арт-директор слот-студии**
- За 10 секунд: это уровень моих игр или «AI-арт»? Кто принимает решения — я или машина?
- Боится: потерять контроль над стилем; получить 200 картинок, которые «почти» в стиле.
- Убедит: картинки уровня топ-слотов; фраза «art director approves or regenerates»; ревизии и возврат к прошлой версии.
- Насторожит сейчас: дешёвые AI-кадры в герое опровергают текст о качестве. Слово «trained» вызовет вопрос «на чём».

**2. Продюсер / COO**
- За 10 секунд: сколько тайтлов и рескинов в год это даст той же команде.
- Боится: ещё один инструмент, который знает один человек; пилот без измеримого результата.
- Убедит: схема «четыре очереди → параллельно»; путь запроса от партнёра до выдачи; пилот на своей игре.
- Насторожит сейчас: «1–2 mo», «3×», «Days» без источника; про процесс и согласования на v3 нет ничего.

**3. Технический художник / аниматор Spine**
- За 10 секунд: что будет с моими ригами и именами; меня заменяют или разгружают?
- Боится: «автоанимация» сломает кости, тайминг и экспорт; его работу обесценят.
- Убедит: Animation Studio показан как редактор (таймлайн, библиотека, экспорт в Spine 4.2–3.8); «skeleton, skin and animation names do not change»; «hero moments stay with your animators».
- Насторожит сейчас: Animation Studio на v3 отсутствует; нода «Spine rig · reskinned» без единого кадра редактора.

**4. CTO / инженер**
- За 10 секунд: что на выходе и как это попадает в наш движок.
- Боится: ручная перепривязка ассетов, закрытый формат, зависимость от вендора.
- Убедит: «same names, same structure»; конкретные форматы; API; честное «Unity plugin in beta».
- Насторожит сейчас: чипы «Unity», «Animated SVG», «Your engine · API» без уточнений выглядят как обещание всего сразу.

**5. Закупщик крупной студии (Hacksaw-класс)**
- За 10 секунд: кто владеет результатом, где лежат данные, зрелый ли поставщик.
- Боится: IP уйдёт в чужое обучение; юристы не подпишут.
- Убедит: отдельная секция владения, а не строка в футере; ЕС; ID в каждом экспорте; «no rights kept, no royalties».
- Насторожит сейчас: владение спрятано в FAQ; нет ни слова о ревью и доступе внешних участников.

**6. Владелец небольшой студии**
- За 10 секунд: это для команды в пять человек или только для гигантов?
- Боится: порог входа, зависимость от специалистов, которых у него нет.
- Убедит: весь путь до билда на одном холсте; «no queue behind a technical artist»; «bring a game».
- Насторожит сейчас: блок нод читается как сложный инструмент без объяснения, что делает каждый шаг.

**Выводы**
1. Герой должен за одну фразу сказать, что это и чем кончается: платформа, от референса до играбельного билда.
2. Качество картинок — часть доказательства. Слабый арт обнуляет текст для арт-директора.
3. Нужна причинная история: боль (очереди) → как работает (шаги с настоящими названиями) → результат (билд).
4. Animation Studio — главное отличие от генераторов, ему нужна своя секция с настоящим кадром редактора.
5. Командный слой (запрос, ревью, роадмап, выдача) отсутствует на v3, хотя именно он продаёт продюсеру и закупщику.
6. Владение и данные — отдельная секция с точными формулировками, без обещаний за третьих лиц.
7. Каждая цифра либо подтверждена владельцем, либо убрана. Длина — до 10 секций, одна мысль на секцию.

**Чему учат референсы**
- Figma Weave: продаёт не модели, а «видимый, повторяемый пайплайн» и «измени одну часть, не пересобирая остальное». Берём для секции холста.
- Linear: одна секция — одна идея, в герое одна фраза и настоящий кадр продукта. Берём ритм.
- Runway: разборы ругают главную за то, что ведёт с названий моделей, а не с результата покупателя, и не называет, для кого продукт. Мы называем аудиторию в первой строке и не называем вендоров.
- Rive: в сравнении со Spine прямо называет условия владения («no royalties, no runtime fees»). Берём прямоту для секции владения.

---

## 2. Диагноз нынешней версии

**Что не работает**
- Блок «One line from reference to build»: шесть карточек появляются по скроллу, но между ними нет причинности. «Style · trained once», «Promo · every size», «Build» — итоги, а не действия. Зритель не понимает, кто что делает и почему провод идёт сюда. Счётчик «00:48 · package» ничего не обещает.
- Боль нигде не названа: v3 сразу показывает решение.
- Цифры «1–2 mo», «3×», «Days» стоят до того, как показан механизм, и поэтому не убеждают.
- Нет Animation Studio, команды и процесса, владения (кроме одного FAQ).
- Таблица «Not a generator. Not a template.» спорит с конкурентами раньше, чем показан продукт.
- Картинки: разные темы и качество в одном блоке; баннеры не выглядят производными от одного ключевого арта.

**Что в деке и платформе сильнее, чем на сайте**
- «Every hand-off is a wait» и схема «последовательно → параллельно».
- Animation Studio: пресеты по моментам, скелеты и частицы в одной сцене, экспорт в Spine.
- «Change three pictures, get the whole promo pack».
- Roadmaps: Request → Plan → Approve on pictures → Hand over.
- «Your team runs it. You own everything it makes.»
- Из платформы: изменения идут вниз по графу; ревизии у каждой картинки; ID выдачи в каждом файле.

**Чем заменить блок нод.** Три секции подряд:
1. **Боль** — четыре стола и ожидание между ними.
2. **Как работает** — тот же холст, но каждый шаг назван так, как нода называется в продукте, и объяснён одной строкой: Style → AI Image → Cut out → Animation Studio → Atlas → Packaging → Build.
3. **Результат** — играбельный билд по ссылке; дальше рескин показывает тот же граф с заменённым артом.

---

## 3. Новая структура страницы (10 секций)

| # | Секция | Чей вопрос закрывает | Заголовок | Эффект | Визуал |
|---|---|---|---|---|---|
| 1 | Hero | все: «что это?» | Ship more games. Same art team. | split-text + parallax | IMG-01 ключевой арт |
| — | Лента шагов (разделитель) | — | настоящие названия шагов | marquee | текст |
| 2 | Боль | продюсер, владелец | Every hand-off is a wait. | pin+scrub: 4 дорожки сходятся в одну | SVG-схема, без картинок |
| 3 | Как работает (холст с нодами) | арт-директор, владелец, CTO | One canvas, from reference to build. | pin+scrub, 7 шагов, провода рисуются | настоящий кадр холста + IMG-06, 08, 12 в нодах |
| 4 | Animation Studio | аниматор, теххудожник | Symbol animation in minutes. Reused on every reskin. | 3D-наклон кадра редактора + sticky-список | запись редактора, IMG-06 → IMG-07, IMG-13 |
| 5 | Рескин | продюсер, арт-директор | Same game. Same rig. New theme. | wipe-переход между темами + счётчик | IMG-03, 04, 05; IMG-08, 09 |
| 6 | Промо-пак | продюсер, маркетинг | Change three pictures. Get the whole promo pack. | pin+scrub: размеры разлетаются из ключевого арта; счётчики | IMG-01, 10, 11 |
| 7 | Пакет и билд | CTO | Out comes a build. Not a folder. | 3D-наклон | кадр Packaging, билд в рамке браузера |
| 8 | Команда и процесс | продюсер, закупщик | From request to go-live, in one place. | horizontal travel, 4 шага | кадры Roadmap, Discussion page с пинами |
| 9 | Владение + FAQ | закупщик, арт-директор | Your art. Your rigs. Your game. | split-text, sticky-список карточек | типографика, иконки |
| 10 | CTA | все | Bring a game. Watch it ship. | split-text + parallax (орб) | без картинок |

**Где что живёт**
- Animation Studio — секция 4 (и шаг 04 в секции 3).
- Ноды как рабочее пространство — секция 3.
- Рескин — секция 5.
- Пакет и билд — секция 7 (и шаги 05–07 в секции 3).
- Команда и процесс — секция 8.
- Безопасность и владение — секция 9, плюс строка в герое.

**Ритм.** Закреплённых (pin) секций четыре: 2, 3, 5, 6. Таблица сравнения убрана, её смысл — в одной строке секции 3.

---

## 4. Полные тексты (English)

### Nav
Product · Animation · Reskins · Team · Ownership · FAQ — **Book a walkthrough**

### 1. Hero
**Eyebrow:** Art production platform for game studios

**H1:** Ship more games. Same art team.

**Sub:** ToonStudio takes a game from references to a playable build on one shared canvas. Art, animation, Spine, atlases and packaging in one place, with your art director approving every step.

**Buttons:** Book a walkthrough → · See how it works

**Proof row:**
- Runs on your Spine rigs
- Ends in a playable build
- Everything you make is yours

### Marquee
Style ✦ AI Image ✦ Cut out ✦ Animation Studio ✦ Spine ✦ Atlas ✦ Packaging ✦ Build

### 2. The problem
**Eyebrow:** The problem

**H2:** Every hand-off is a wait.

**Body:** Art goes to animation. Animation goes to a technical artist. A developer makes the build. A reskin is a handful of art decisions, and it still queues behind four desks.

**Diagram labels:** Art · wait · Animation · wait · Technical artist · wait · Developer · wait · Build

**After the scrub:** On one canvas the four lanes run side by side. Same people. No queue between them.

**Three lines under the diagram:**
- **One good image is easy.** A consistent game is the real job.
- **Small variants cost like new games.** A seasonal edition still goes desk to desk.
- **PNGs are not a build.** The first playable arrives days after the art did.

### 3. How it works
**Eyebrow:** How it works

**H2:** One canvas, from reference to build.

**Intro:** Every step is a node. Every wire is a hand-off that no longer waits. Change one thing and everything downstream follows.

**Steps (label · line):**
- **01 · Style** — Bring 10–20 of your own images. ToonStudio reads the look and holds it for the whole team. No prompt-writing about colour or composition.
- **02 · AI Image** — Symbols, characters and backgrounds in that look. Every picture keeps its revisions. Your art director approves or regenerates.
- **03 · Cut out** — Approved art becomes layers and parts ready to animate, from your PSD or by selecting parts on the picture.
- **04 · Animation Studio** — Motion from a preset library, tuned on a timeline, exported as Spine.
- **05 · Atlas** — Work large. Atlases are repacked to the sizes the game needs, with a mobile variant.
- **06 · Packaging** — Art, animation and sound drop into your game's template, under the names your engine already expects.
- **07 · Build** — One button. The game is playable at a link in under a minute.

**Closing line:** Generators stop at a picture. This stops at a build.

### 4. Animation Studio
**Eyebrow:** Animation Studio

**H2:** Symbol animation in minutes. Reused on every reskin.

**Body:** An animation editor inside the platform, built for slot symbols and exported as Spine. Start from a preset, tune it on the timeline, see it play. Swap the picture and the same motion runs on the new art.

**Sticky list:**
- **Presets by moment.** Idle, land, win, anticipation, big win, bonus.
- **Skeletons and particles in one scene.** Edit them side by side and see the result as it will play.
- **A whole symbol set at once.** One motion, applied across the set.
- **Your existing Spine files.** Upload a rig and put new art on the same bones and timing.
- **Export to Spine 4.2.** With paths down to 3.8 for older runtimes.

**Footnote:** Character acting and hero moments stay with your animators. The repetitive part leaves their desk.

### 5. Reskins
**Eyebrow:** Reskins

**H2:** Same game. Same rig. New theme.

**Body:** Build the game once and it becomes the template. A new theme is new art on the same layout, the same rigs and the same build. Skeleton, skin and animation names do not change, so nothing is re-wired.

**Theme labels:** Jade Tide · Ember Forge · Frost Citadel

**Three uses:**
- **Seasonal editions.** A holiday skin without a new production.
- **Partner exclusives.** A branded version for one operator.
- **Sequels.** Same characters and look, new game.

**Sub-block H3:** Producers run reskins. Artists keep making games.

**Sub-block body:** Publish your pipeline as a guided workflow: pick, approve, build. Your art director decides which steps exist and what stays fixed.

**Counter:** ~10 min — a guided reskin from an established template, brief to playable build.

### 6. Promo pack
**Eyebrow:** Promo

**H2:** Change three pictures. Get the whole promo pack.

**Body:** Background, character and logo feed every size: store tiles, lobby banners, icons, stories. When the key art changes, every size follows.

**Labels:** background · character · logo → banner_1920x1080 · lobby_1200x630 · leaderboard_970x250 · story_1080x1920 · tile_1080 · icon_300

**Counters:** 50+ assets · ~15 min · one button

**Line:** Named and sized to spec. Nobody crops thirty images by hand again.

### 7. Package and build
**Eyebrow:** Package and build

**H2:** Out comes a build. Not a folder.

**Body:** The output is the package your engine reads and a playable game at a link. The person with the opinion makes the change and sees it in the game.

**Bullets:**
- **Same names, same structure.** Finished art lands where the placeholder was.
- **A build for every review.** Producer, art director or partner opens the link and plays.
- **Layered PSDs** when an artist wants to take over.

**Chips:** Spine · Atlases · Sprite sheets · Layered PSD · Locales · HTML5 build at a link · API

### 8. Team and process
**Eyebrow:** Team and process

**H2:** From request to go-live, in one place.

**Body:** The work, the feedback and the schedule sit next to the art. No spreadsheet on the side. No screenshots in chat.

**Four steps:**
- **Request.** Partners ask in a form: which game, what changes, by when.
- **Plan.** Your producer schedules it in Roadmaps and starts from that game's last reskin project.
- **Review.** Reviewers pin comments on the pictures, then approve or ask for a change. External reviewers can comment and nothing else.
- **Hand over.** Private downloads and builds that open in the browser. Every export carries a delivery ID.

**Row under the steps:**
- **Live on one canvas.** Artist, animator and art director in the same project at the same time.
- **Comments and tasks** on any node.
- **Notices** by email, Slack, Telegram or push.

### 9. Ownership
**Eyebrow:** Ownership

**H2:** Your art. Your rigs. Your game.

**Body:** You own everything you make here: artwork, animations, packages and styles. ToonStudio keeps no rights and takes no royalties.

**Cards:**
- **Not visible to another studio.** What you upload and make stays inside your organisation.
- **No training on your work.** ToonStudio trains no models on your art.
- **People decide.** Every generation is proposed, then approved or regenerated by your art director.
- **Hosted in the EU.** Data centres in France.
- **Traceable exports.** Each exported file carries a delivery ID.

**Line:** AI is one capability inside it. It is not the point of it.

### FAQ (inside section 9)
**H3:** Before the call

- **Is this only for slot games?** No. Slots are here because art volume peaks there. The same pipeline fits any game with skins, seasons or sequels.
- **Will it match our house style?** The look is learned from your own references and held across every asset. Your art director judges the result like work from any artist.
- **We animate in Spine. What happens to our rigs?** They stay intact. Skeleton, skin and animation names do not change. Only the artwork does.
- **Which engines does it deliver to?** Anything that reads Spine data and standard atlases, including Pixi, Phaser and Cocos. A Unity plugin is in beta. Templates can be pulled from GitLab. Other delivery formats are set up with your team.
- **What still needs people?** Direction and polish. Art directors, animators and designers decide, and final polish on hero art is an artist's call. What goes away is exporting, resizing, re-wiring and rebuilding.
- **Can we try it on one of our own games?** That is how it starts. Bring a title, and we set up a pilot on your own assets with your team hands-on.
- **What about pricing?** Scope drives it. We talk numbers once you have seen your own title go through.

### 10. CTA
**Eyebrow:** Start with your own title

**H2:** Bring a game. Watch it ship.

**Sub:** A walkthrough on one of your titles, then a pilot: we set it up, we ship together, you run it.

**Button:** Book a walkthrough →

**Footer:** © 2026 ToonStudio · support@toonstudio.ai · ToonStudio trains no models on your work.

---

## 5. Бриф на картинки

**Правила**
- Три оригинальные темы, без сходства с существующими играми: **Jade Tide** (затонувший храм, нефрит и золото, бирюзовый свет — совпадает с акцентом сайта), **Ember Forge** (вулканическая кузница, оранжевый и багровый), **Frost Citadel** (ледяная цитадель под северным сиянием, фиолетовый и холодный голубой). Темы выбраны так, чтобы в них не было вывесок, надписей и знаков.
- Интерфейс продукта (холст, Animation Studio, Roadmap, Discussion page, Packaging) — только настоящие записи экрана, не генерация.
- Порядок: IMG-01 задаёт стиль. IMG-02 задаёт раскладку. Всё остальное — image-to-image от одного из них.
- Лучше собрать все картинки в самом ToonStudio (Style → AI Image → Cut out → Composition): тогда страница сама служит примером.
- Символы — только предметы и существа. Без карточных рангов, цифр, букв, рун, вывесок.

**Общий блок стиля (добавлять в начало каждого промпта):**
> Premium casino slot game art, top-tier studio production quality. Stylised 3D-painted look with hand-polished finish, rich volumetric lighting, strong rim light, deep layered depth with atmospheric haze, crisp silhouettes, saturated but controlled palette, glossy materials with accurate specular highlights, subtle bloom, high micro-detail, clean edges. No text, no letters, no numbers, no card ranks, no runes or glyphs, no signs, no logos with writing, no watermarks, no signatures.

**Общий негатив:**
> text, letters, numerals, typography, runes, signage, watermark, blurry, muddy colours, flat lighting, warped geometry, extra limbs, duplicated symbols, low detail, noisy texture, photo-realism, stock 3D look

| ID | Роль на странице | Формат | Как делать |
|---|---|---|---|
| IMG-01 | Герой (секция 1); источник для промо (секция 6) | 16:9 | с нуля, эталон стиля |
| IMG-02 | Мастер раскладки (на сайте не показывается) | 16:9 | с нуля, серый макет |
| IMG-03 | Рескин, тема 1 (секция 5) | 16:9 | i2i от IMG-02, стиль от IMG-01 |
| IMG-04 | Рескин, тема 2 (секция 5) | 16:9 | i2i от IMG-02, низкая сила изменения |
| IMG-05 | Рескин, тема 3 (секция 5) | 16:9 | i2i от IMG-02, низкая сила изменения |
| IMG-06 | 6 символов: ноды в секции 3, редактор в секции 4 | 16:9, лист 3×2 | стиль от IMG-01, затем нарезать |
| IMG-07 | Те же 6 символов в другой теме: «swap the picture» в секции 4 | 16:9, лист 3×2 | i2i от IMG-06 |
| IMG-08 | Персонаж для рига (секции 3 и 5) | 9:16 | стиль от IMG-01 |
| IMG-09 | Тот же риг, новый скин (секция 5) | 9:16 | i2i от IMG-08, поза без изменений |
| IMG-10 | Три источника промо: фон, эмблема (секция 6) | 16:9 и 1:1 | из IMG-01: удалить персонажа; эмблема отдельно |
| IMG-11 | Баннеры: история, плитка, лидерборд (секция 6) | 9:16, 1:1, 16:9 (кадрировать до 970×250) | только кроп и дорисовка IMG-01 |
| IMG-12 | Абстракция «стиль по референсам» (шаг 01 секции 3) | 16:9 | с нуля, стиль от IMG-01 |
| IMG-13 | Вспышка большого выигрыша, частицы (секция 4) | 1:1 | стиль от IMG-01, чёрный фон |

**IMG-01 · Hero key art · 16:9**
> A heroic sea-priestess guardian in jade and gold armour stands on the right third of the frame inside a vast sunken temple, holding a glowing teal orb. Colossal carved pillars with plain geometric relief recede into deep water haze, shafts of teal moonlight cut through from above, drifting gold motes, schools of tiny glowing fish. Foreground coral and broken gold relics frame the bottom right. The left and lower-left third stay dark and uncluttered, near-black teal, for headline space. Cinematic wide shot, low camera, strong depth, teal and gold palette on near-black.

**IMG-02 · Layout master · 16:9**
> Neutral grey-box mockup of a slot game screen, front view, perfectly centred and symmetrical. A 5-column by 3-row reel grid of identical blank rounded square cells with even gaps, inside a simple rectangular frame occupying the central 70% of the width. Below it a flat control bar with one large round button in the centre, two small round buttons on each side, and two blank rounded plaques at far left and far right. Above the grid one blank emblem plate. Flat grey shades only, no theme, no decoration, no perspective, orthographic.

**IMG-03 · Game screen, Jade Tide · 16:9**
> Using the reference layout exactly: same 5 by 3 grid, same cell size and gaps, same frame position, same control bar with one large round centre button, four small round buttons and two blank plaques, same emblem plate. Theme: sunken jade temple. Reel frame carved from jade with gold inlay, cells show fifteen object symbols from this set: gold trident, jade mask, pearl in shell, teal crystal, bronze helmet, glowing orb. Background behind the frame: temple pillars in deep water haze with teal light shafts. Buttons are polished gold with simple icon-only shapes. Blank plaques stay empty.

**IMG-04 · Game screen, Ember Forge · 16:9**
> Using the reference layout exactly: identical 5 by 3 grid, identical cell size, gaps, frame position, control bar, button count and positions, blank plaques and emblem plate. Change only materials, symbols and background. Theme: volcanic forge. Reel frame of black iron with glowing molten seams, cells show object symbols: forge hammer, ember gem, iron shield, molten crown, anvil, bronze gauntlet. Background: cavern forge with lava falls, orange glow, drifting sparks and smoke. Buttons are dark iron with ember-lit simple icon-only shapes. Orange and crimson palette on near-black.

**IMG-05 · Game screen, Frost Citadel · 16:9**
> Using the reference layout exactly: identical 5 by 3 grid, identical cell size, gaps, frame position, control bar, button count and positions, blank plaques and emblem plate. Change only materials, symbols and background. Theme: ice citadel under an aurora. Reel frame of carved translucent ice with silver trim and violet inner glow, cells show object symbols: ice crystal shard, silver wolf-head crest, frost crown, aurora gem, silver horn, snow owl figurine. Background: frozen citadel towers on a cliff, violet and green aurora, falling snow, cold haze. Buttons are frosted silver with simple icon-only shapes. Violet and ice-blue palette on near-black.

**IMG-06 · Symbol sheet, Jade Tide · 16:9**
> Six separate slot symbols arranged in a clean 3 by 2 grid with wide even spacing, each centred in its own cell, none touching or overlapping. Symbols: gold trident, jade mask, pearl in an open shell, teal crystal cluster, bronze helmet, glowing orb in a gold claw. Each is a chunky, readable object with a bold silhouette, three-quarter view, consistent top-left key light and teal rim light, soft contact glow, same scale and visual weight. Plain flat dark neutral background, no floor, no shadows cast on background, no frames.

**IMG-07 · Symbol sheet, Ember Forge · 16:9**
> Keep the 3 by 2 grid, positions, scale, viewing angle and silhouette size of the reference sheet exactly. Replace each object with its forge-theme counterpart: forge hammer, ember gem, iron shield, molten crown, anvil, bronze gauntlet. Black iron, molten glow, orange rim light, same top-left key light. Plain flat dark neutral background, no frames.

**IMG-08 · Rig character, Jade Tide · 9:16**
> Full-body character for 2D skeletal animation: the sea-priestess guardian in jade and gold armour, standing in a relaxed A-pose, three-quarter front view, arms held slightly away from the body, legs apart, hands open with fingers visible, hair and cape hanging clear of the limbs. Every limb, weapon and armour piece clearly separated with no overlap, full figure in frame with margin on all sides. Even studio lighting with gentle teal rim light. Plain flat dark neutral background, no ground shadow, no props on the floor.

**IMG-09 · Same character, Ember Forge skin · 9:16**
> Keep the pose, proportions, silhouette, camera angle and framing of the reference character exactly. Change only costume and materials: black iron and ember-lit forge armour, molten seams, orange rim light, soot-dark cape of the same shape and length. Same separation between limbs. Plain flat dark neutral background.

**IMG-10 · Promo sources · 16:9 and 1:1**
> (a) 16:9, from IMG-01: the same sunken temple scene with the character removed and the background completed behind her, same light and palette.
> (b) 1:1: a wordless game emblem, a gold trident crossed over a jade wave inside a round gold medallion, embossed metal, teal glow, centred on a plain flat dark background. No ribbon, no banner, no plaque.

**IMG-11 · Banner set · crops of IMG-01**
> Produce by outpainting and cropping IMG-01 only, never by new generation. (a) 9:16 story: character centred, temple extended upward, emblem space at the top. (b) 1:1 tile: character from the waist up, orb in frame. (c) Ultra-wide strip cropped from a 16:9 outpaint: character at right, long dark temple to the left. Keep the character's face, armour and lighting identical across all three.

**IMG-12 · Style from references · 16:9**
> Abstract studio visual. On the left, a loose fan of a dozen small floating art cards showing varied jade-and-gold game art fragments, slightly different in angle and size. Thin teal light threads run from every card into a single faceted crystal prism at the centre. On the right, the prism emits one clean beam that resolves into a neat row of five matching symbols in exactly the same style. Near-black background, shallow depth of field, teal glow, fine dust particles. No interface elements.

**IMG-13 · Big-win burst · 1:1**
> A radial burst of plain smooth gold coins without any markings, teal sparks, light streaks and soft glow rings exploding outward from the centre, motion-frozen, high contrast. Pure black background for additive blending, nothing else in frame.

**Проверка «одинаковости» рескина.** Наложить IMG-03, 04, 05 с прозрачностью 50%: сетка, рамка и кнопки должны совпасть. Если генератор сдвигает раскладку, собрать экраны композицией: рамка и UI как отдельные слои поверх фона, символы из IMG-06 и IMG-07 расставить по сетке. Этот способ точнее и повторяет реальный рескин в продукте.

---

## 6. Что НЕ делать и риски

**Обещания**
- Не писать «train», «fine-tune», «your own model». Обучения модели в продукте нет. В задаче стоит «обучение стиля» — решение за владельцем; до него на сайте «learned from your references».
- Не обещать за внешних AI-провайдеров («nothing leaves», «never retained»). Формулировка только от первого лица.
- Не упоминать SSO, audit log, SLA, SOC 2, ISO, выбор региона, удаление данных по запросу.
- Не писать «who took what and when» про экспорты, пока клиентский интерфейс журнала выдачи не подтверждён.
- Не выносить Git pull request в заголовки. Unity — только как beta. Animated SVG убрать до подтверждения.
- Не называть AI-вендоров и модели. Не называть клиентов и их цифры (20 человек, 120–130 рескинов).
- Не писать «no other tool», «only here».

**Цифры, которые должен подтвердить владелец**
- «~10 min» на управляемый рескин; «50+ assets» и «~15 min» на промо-пак (на боевом сайте стоит «under a minute» — оставить одно значение).
- «10–20 images» для стиля; «under a minute» для билда.
- «1–2 months» и «3×» убраны из плана: источника нет. Вернуть можно после пилота с измеренной базой.

**Перегруз и длина**
- Не больше четырёх закреплённых секций, каждая не длиннее 3–4 экранов скролла.
- Sound lab, 3D, AI Video, Paint, Enhance на главную не выносить: это материал для страницы продукта.
- В секции холста — семь шагов и ни одной лишней ноды.
- На мобильных pin+scrub и horizontal travel заменить обычным вертикальным списком; `prefers-reduced-motion` уже учтён в коде.

**Образы**
- Не смешивать темы в одном блоке, кроме рескина.
- Не использовать сгенерированные «скриншоты интерфейса».
- Любая буква или цифра на картинке — брак. Проверять каждую.
- Не копировать персонажей и символы существующих игр.

**Тон.** Не начинать с AI и не спорить с конкурентами таблицей.

---

## Главное, что изменено

1. Вместо случайного набора нод — история из трёх секций: боль (четыре очереди), семь шагов с настоящими названиями нод, результат (билд по ссылке).
2. Animation Studio и «Команда и процесс» получили свои секции: на v3 их не было, а именно они убеждают аниматора, продюсера и закупщика.
3. Владение вынесено из FAQ в отдельную секцию с формулировками, которые выдержат проверку: только то, что подтверждено в inventory.
4. Убраны неподтверждённые обещания и цифры («trained», Animated SVG, Unity без beta, «3×», «1–2 mo»); спорные оставлены списком на подтверждение.
5. Картинки строятся от одного ключевого арта и одного мастера раскладки, поэтому рескин выглядит как тот же слот, а баннеры — как один арт в разных размерах.
