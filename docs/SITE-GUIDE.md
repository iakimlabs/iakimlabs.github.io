# iakimlabs.com — руководство по сайту (техническая документация)

🇬🇧 [English version](SITE-GUIDE.en.md)

Сайт студии на **GitHub Pages + Jekyll + Bootstrap 5**. Сборка не нужна: GitHub сам собирает сайт при каждом push.

## Структура

```
_config.yml            настройки сайта (название, email, домен)
_data/
  studio.yml           тексты «о студии», услуги, принципы, имя основателя
  navigation.yml       пункты меню
  languages.yml        языки в меню перевода (Google Translate)
  statuses.yml         статусы приложений (On Google Play, Closed testing…)
_apps/                 ← одно приложение = один .md файл
  mousecrumbs.md
_projects/             ← один веб-проект (кейс) = один .md файл
  ifs.md
web/index.html         список веб-проектов
apps/
  index.html           каталог (фильтры + поиск)
  mousecrumbs/privacy.md   страница политики конфиденциальности
assets/
  apps/<slug>/         иконка и скриншоты приложения
  projects/<slug>/     обложка и скриншоты веб-проекта
  css/main.css         стили (цвета — переменные в начале файла)
  js/main.js           тема, перевод, фильтры, форма
index.html, about.html, contact.html, privacy.md, 404.html
CNAME                  iakimlabs.com
```

## Как добавить приложение (3 шага)

1. **Скопируйте** `_apps/mousecrumbs.md` → `_apps/<slug>.md` (slug — латиницей, например `screenscan`).
   Заполните поля в шапке: `title`, `tagline`, `type: game|app`, `status`, `package`, `features`, `privacy` и т.д.
   Под шапкой — описание в Markdown.
2. **Положите картинки** в `assets/apps/<slug>/`: `icon.png` (512×512) и скриншоты, затем пропишите пути в `icon:` и `screenshots:`.
3. **Создайте страницу политики** `apps/<slug>/privacy.md`:
   ```yaml
   ---
   layout: privacy
   app: <slug>
   permalink: /apps/<slug>/privacy/
   ---
   ```
   - **Вариант A — свой текст:** напишите политику на Markdown под шапкой (так сделано у Mouse Crumbs).
   - **Вариант Б — по шаблону:** оставьте тело страницы пустым и заполните блок `privacy:` в файле приложения (`collects_personal_data`, `data`, `services`) — стандартный текст сгенерируется сам.
   - Необязательные поля в файле приложения: `support_email` (отдельный адрес для приложения) и `privacy.updated` (дата вступления политики в силу).

Приложение автоматически появится в каталоге, на главной (если `featured: true`), в футере и в sitemap.
Его страница: `https://iakimlabs.com/apps/<slug>/`, политика: `https://iakimlabs.com/apps/<slug>/privacy/` — эту ссылку указываете в Play Console.

**Статусы:** `live` (кнопка «Get it on Google Play»), `closed-testing` (кнопки «Become a tester» / «Tester link»), `in-development`, `coming-soon`.
Ссылки на Google Play строятся из `package` автоматически.

### Добавление iOS, Windows или Steam

Приложение без поля `platforms` считается только для Android. Поддерживаются платформы `Android`, `iOS`, `Windows`, `Steam`. Чтобы добавить, правьте только файл приложения:

```yaml
platforms: [Android, iOS]
android_status: live            # статус по платформе (если нет — берётся `status`)
ios_status: testflight          # live | testflight | in-development | coming-soon
ios_url: https://apps.apple.com/app/id0000000000        # когда ios_status: live
ios_testflight_url: https://testflight.apple.com/join/XXXX   # когда ios_status: testflight
min_ios: "16.0"
windows_status: live            # Windows: live | in-development | coming-soon
windows_url: https://example.com/download/app-setup.exe
min_windows: "Windows 10+"
steam_status: coming-soon       # Steam: live → «Get it on Steam», иначе «Wishlist on Steam», если задан steam_url
steam_url: https://store.steampowered.com/app/0000000/
```

Для игры только под Windows или Steam укажите, например, `platforms: [Windows, Steam]` — `package` не нужен.

- Кнопки, бейджи статусов, значки платформ на карточке и фильтры **In testing** и по платформам в каталоге появляются сами (фильтры платформ видны, когда в каталоге есть не только Android-приложения).
- Статус `testflight` = «TestFlight beta». Подпись «live» зависит от платформы (On Google Play / On the App Store / Available / On Steam).
- **Официальные бейджи магазинов:** сейчас кнопки — простые текстовые заглушки. Скачайте фирменные бейджи Google и Apple, положите в `assets/img/badges/` и укажите пути в `badges.google_play` / `badges.app_store` в `_config.yml`. Соблюдайте правила использования бейджей.
- Когда iOS-приложение выйдет, добавьте в футер строку о товарном знаке Apple («App Store is a service mark of Apple Inc.»).

## Веб-проекты

Веб-приложения и кейсы лежат в разделе **Web** (`/web/`). Каждый проект — один Markdown-файл в `_projects/`; скопируйте `_projects/ifs.md` и поправьте front matter:

- `title`, `short_title`, `tagline`, `summary` (текст карточки), `order`, `featured`, `accent`, `type`, `year`, `tags`;
- `cover` — картинка карточки (16:9, кладите в `assets/projects/<slug>/`);
- `stats` (плитки «значение + подпись»), `features` (иконка, заголовок, текст), `decisions` (заголовок, текст);
- `screens` — список `src` и `caption`; оставляйте несколько лучших скриншотов, WebP шириной до 1600 px;
- текст под front matter (Markdown) — вводная часть: задача и решение.

Проект сам появляется на `/web/`, на главной и в sitemap. На скриншотах — только демонстрационные данные: без названий заказчиков и реальных документов.

## Публикация на GitHub Pages

1. Создайте репозиторий **`iakimlabs.github.io`** в аккаунте `iakimlabs` и загрузите туда эти файлы.
2. *Settings → Pages*: Source = **Deploy from a branch**, ветка `main`, папка `/ (root)`.
3. *Settings → Pages → Custom domain*: `iakimlabs.com` (файл `CNAME` уже есть). После проверки DNS включите **Enforce HTTPS**.

### DNS у регистратора домена

| Тип | Имя | Значение |
|-----|-----|----------|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| AAAA | @ | 2606:50c0:8000::153 |
| AAAA | @ | 2606:50c0:8001::153 |
| AAAA | @ | 2606:50c0:8002::153 |
| AAAA | @ | 2606:50c0:8003::153 |
| CNAME | www | iakimlabs.github.io |

Рекомендуется также подтвердить домен в *GitHub → Settings → Pages → Verified domains* (TXT-запись), чтобы его нельзя было привязать к чужому репозиторию.

## Локальный просмотр (необязательно)

```bash
bundle install
bundle exec jekyll serve
# http://localhost:4000
```

## Перевод

Меню с иконкой 🌐 — перевод через Google Translate. Скрипт Google загружается **только** когда выбран язык, отличный от английского
(выбор хранится в cookie `googtrans`). Названия бренда и приложений помечены `notranslate`, чтобы не переводились.
Список языков — в `_data/languages.yml`.

## Перед запуском проверьте

- [ ] В файле приложения реальные `package`, `min_android`, `version`, `updated` (как в сборке)
- [ ] Политика соответствует тому, что реально делает приложение (реклама, аналитика, разрешения, сбор данных)
- [ ] Иконка (512×512) и скриншоты лежат в `assets/apps/<slug>/`
- [ ] В Play Console указан адрес политики: `https://iakimlabs.com/apps/<slug>/privacy/`
- [ ] После релиза: `status: live`
- [ ] Тексты в `_data/studio.yml` (о студии, услуги) актуальны


## Studio redesign / A09

Current architecture and publication scope: [REDESIGN-ARCHITECTURE.md](REDESIGN-ARCHITECTURE.md), [REDESIGN-PRODUCTS.md](REDESIGN-PRODUCTS.md). The complete catalog is `/products/`; `/apps/`, `/games/`, `/engineering/`, `/labs/` are direction pages. The active palette is selected in `_data/theme.yml`; generated theme CSS and per-palette brand files supply the colors. Pre-release records use the studio-product layout without invented store links or privacy policies. Journal: [JOURNAL-GUIDE.md](JOURNAL-GUIDE.md). Only explicit owner approval permits main deployment. See [REDESIGN-QUALITY.md](REDESIGN-QUALITY.md) for gate checks.
