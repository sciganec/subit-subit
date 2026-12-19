# Індекс застосунків (`apps/`)

Інтерактивні HTML-застосунки, специфікації та супутні матеріали.
HTML-файли відкриваються локально в браузері; сервер не потрібен.

## Інтерактивні HTML-застосунки

| Застосунок | Файл | Опис |
| :-- | :-- | :-- |
| Гастрономічний Атлас | [`gastronaut/gastronomic_atlas.html`](gastronaut/gastronomic_atlas.html) | 3D-сцена та довідник продуктів у стилі препаратного атласу |
| Гастронавт | [`gastronaut/gastronautus.html`](gastronaut/gastronautus.html) | React-застосунок (збірка в одному HTML-файлі) |
| Космологія Данте (SUBIT-TOPOS) | [`subit_dantis/Cosmologia Dantis v1.1 · SUBIT-TOPOS.html`](subit_dantis/Cosmologia%20Dantis%20v1.1%20%C2%B7%20SUBIT-TOPOS.html) | Атлас космології Данте |
| SUBIT-KIRCHER | [`subit_kircher/subit_kircher.html`](subit_kircher/subit_kircher.html) | Атлас-енциклопедія «Атанасій Кірхер, Людина-Універсум» |
| SUBIT-KKTO | [`subit_kkto/subit_KKTO.html`](subit_kkto/subit_KKTO.html) | Атлас 64 архетипних позицій |
| SUBIT 3D | [`subit_interactive_3D.html`](subit_interactive_3D.html) | Інтерактивна 3D-візуалізація динаміки станів |

## Папки

| Папка | Зміст |
| :-- | :-- |
| [`gastronaut/`](gastronaut/) | Гастрономічний атлас і застосунок «Гастронавт» |
| [`subit-sketch/`](subit-sketch/) | Специфікації концептуального моделювання (`SUBIT_SKETCH_SPEC.md`, `SUBIT_SKETCH_CAT.md`) |
| [`subit_dantis/`](subit_dantis/) | Специфікація та стаття до атласу «Космологія Данте» |
| [`subit_kircher/`](subit_kircher/) | Специфікації, Python-модель і тести SUBIT-KIRCHER (див. `run_tests.sh`) |
| [`subit_kkto/`](subit_kkto/) | Академічна стаття, практичне застосування, `.docx` |
| [`subit_tech/`](subit_tech/) | Серія документів SUBIT-TECHNOLOGY-HISTOMAP |

## Правила найменування

- Нові папки: `subit_<назва>/`.
- Нові HTML-файли: латиниця в нижньому регістрі, без пробілів і спецсимволів (`&`, `·`).
- Уже наявні назви не перейменовано, щоб не ламати посилання.
