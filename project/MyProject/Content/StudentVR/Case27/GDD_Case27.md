# Дело №27

[К проектам](../README.md) · [Управление](../Movement/GDD_Movement.md) · [Стенд](../TestMaps/README.md)

## Задача игрока

Пройти от звонка в кабинете до четырёх улик в папке.

## Как пройти стенд `TestVR_Case27`

Возьмите трубку и дождитесь окончания. Откройте дверь ключом, нажмите обе защёлки и поднимите крышку. Осмотрите билет и конверт под блюдцем, переверните фото. Выдвиньте ящик и дослушайте запись. Откройте папку в руке.

## Правила и подключение

Для осмотра держите предмет ближе 64 см от глаз и нажмите курок. Две зоны используют одну карту с демонстрационной дверью и общим состоянием. При переносе на два уровня понадобится сохранять список улик и цели между загрузками. Смена уровня со сбросом состояния здесь не используется.

## Модели, интерфейс и звук

Установите CallSeconds и RecordSeconds по длине файлов в Feedback. Отделите трубку от корпуса, если она должна двигаться самостоятельно. В демонстрации карточки раскладываются рядом с папкой. Существующие защёлки можно направить в Signal крышки. Надпись на конверте задаётся в DisplayText.

## Что делает каждый класс

| Blueprint | Поведение и настройка |
| --- | --- |
| [BP_CasePhone](../../../../../docs/StudentVR/Case27/BP_CasePhone.md) | Ставьте на отдельную трубку или используйте единый макет. Захват начинает запись Feedback. Время разговора задайте под длительность вашей записи. |
| [BP_CaseFile](../../../../../docs/StudentVR/Case27/BP_CaseFile.md) | При нажатии курка покажите или спрячьте карточки около папки. В четырёх полях Card назначьте отдельные предметы CaseCard. |
| [BP_CaseCard](../../../../../docs/StudentVR/Case27/BP_CaseCard.md) | После осмотра оригинала карточка регистрируется в папке. При открытии папки возьмите карточку и нажмите курок для чтения. |
| [BP_InspectedClue](../../../../../docs/StudentVR/Case27/BP_InspectedClue.md) | Поднесите предмет к лицу в пределах InspectDistance и нажмите курок. Для фотографии дополнительно переверните её вокруг продольной оси. |
| [BP_CaseRecorder](../../../../../docs/StudentVR/Case27/BP_CaseRecorder.md) | Курок переключает Play и Stop. Только непрерывное прослушивание до конца добавляет расшифровку. Задайте RecordSeconds по длине записи Feedback. |
| [BP_CaseNotebook](../../../../../docs/StudentVR/Case27/BP_CaseNotebook.md) | В TrialPhone назначьте телефон. Остальные сигналы приходят от папки по мере регистрации четырёх материалов. |
| [BP_CaseSaucer](../../../../../docs/StudentVR/Case27/BP_CaseSaucer.md) | Положите конверт в Envelope. При первом поднятии блюдца игрок замечает конверт. |

## Связи на карте

В Outliner откройте папку «Механики». Стрелка означает ссылку на другой экземпляр с префиксом T_. В Details выберите его пипеткой. Значения относятся к стенду и могут отличаться от Class Defaults.

| Экземпляр | Класс | Настройки и связи |
| --- | --- | --- |
| `T_Phone` | `BP_CasePhone` | Target → T_Tasks |
| `T_File` | `BP_CaseFile` | Target → T_Tasks, Card1 → T_C1, Card2 → T_C2, Card3 → T_C3, Card4 → T_C4 |
| `T_Tasks` | `BP_CaseNotebook` | TrialPhone → T_Phone, Target → T_End |
| `T_Key` | `BP_SafeKey` | Значения класса |
| `T_Door` | `BP_Door` | Locked = True, OpenOnSignal = False, OpenAngle = -82.0 |
| `T_L` | `BP_StoryButton` | Target → T_Case, ItemID = None, Single = True |
| `T_R` | `BP_StoryButton` | Target → T_Case, ItemID = None, Single = True |
| `T_Case` | `BP_HingedBox` | Inside → T_Ticket, Capacity = 2 |
| `T_C1` | `BP_CaseCard` | Target → T_File, DisplayText = Отправление 19:40 |
| `T_Ticket` | `BP_InspectedClue` | Target → T_C1, DisplayText = Отправление 19:40, ReverseRequired = False |
| `T_C2` | `BP_CaseCard` | Target → T_File, DisplayText = Запись дежурной смены. Г. М. |
| `T_Envelope` | `BP_InspectedClue` | Target → T_C2, DisplayText = Запись дежурной смены. Г. М., ReverseRequired = False |
| `T_C3` | `BP_CaseCard` | Target → T_File, DisplayText = Въезд со двора |
| `T_Photo` | `BP_InspectedClue` | Target → T_C3, DisplayText = Въезд со двора, ReverseRequired = True |
| `T_C4` | `BP_CaseCard` | Target → T_File, DisplayText = Расшифровка записи Антона |
| `T_Plate` | `BP_CaseSaucer` | Envelope → T_Envelope |
| `T_Cup0` | `BP_HandItem` | Значения класса |
| `T_Cup1` | `BP_HandItem` | Значения класса |
| `T_Drawer` | `BP_SlideBox` | DrawerItem → T_Player |
| `T_Player` | `BP_CaseRecorder` | Target → T_C4 |
| `T_End` | `BP_ResultScreen` | DisplayText = Дело собрано |

## Приёмка

Билет показывает 19:40, фото — «Въезд со двора». После Stop до конца записи карточка не открывается. После четырёх находок блокнот подтверждает завершение.

Вернитесь в оранжевый круг «Сначала» за точкой старта и повторите проверку. Бирюзовый круг открывает меню. При замене моделей сначала проверьте размеры Body, положение Grip и UsePoint. Поля для звуков, эффектов и собственных моделей заполняет команда.
