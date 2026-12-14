# Фруктовая драма

[К проектам](../README.md) · [Управление](../Movement/GDD_Movement.md) · [Стенд](../TestMaps/README.md)

## Задача игрока

Пройти пролог, предъявить улики и проверить паспорт Огурца.

## Как пройти стенд `TestVR_FruitDrama`

Пролистайте пролог. Соберите фрукты, поднимите левую руку и правым курком у Огурца начните разговор. Предъявите яблоко и грушу. Отметьте пять полей, подтвердите регион на карте и пролистайте финал.

## Правила и подключение

Улики передают сигнал в отдельные BP_EvidencePage. У страницы задайте ItemID, DisplayText и Target на BP_CucumberTalk. Показываются три слота. В портрет поставьте плоскость с рисунком. Каждая из пяти кнопок паспорта должна иметь Single. У карты в Talk укажите допрос.

## Модели, интерфейс и звук

В прологе и финале используется один класс BP_NovelPanel с двумя кадрами. Нужны две иллюстрации на сцену, по одной картинке на улику, портрет и фон паспорта. В демо отметки заменены кнопками, а проверка региона — отдельным подтверждением курком. На своей карте расставьте кнопки прямо на пяти неверных полях.

## Что делает каждый класс

| Blueprint | Поведение и настройка |
| --- | --- |
| [BP_PalmBook](../../../../../docs/StudentVR/FruitDrama/BP_PalmBook.md) | Свяжите три улики со страницами блокнота. Планшет следует за левой рукой. На открытых страницах показываются иллюстрации и подписи, во время допроса выбирайте их правой рукой. |
| [BP_EvidencePage](../../../../../docs/StudentVR/FruitDrama/BP_EvidencePage.md) | Положите изображение в Visual и подпись в DisplayText. До сигнала от улики страница скрыта и недоступна. Для выбора на допросе нажмите курок. |
| [BP_FruitClue](../../../../../docs/StudentVR/FruitDrama/BP_FruitClue.md) | Передаёт первичный подбор в EvidencePage. Существующий счётчик может сам вызывать Signal на странице. |
| [BP_CucumberTalk](../../../../../docs/StudentVR/FruitDrama/BP_CucumberTalk.md) | Для 2D-портрета используйте плоскость Visual с материалом. Начните разговор курком и предъявите две улики в нужном порядке. |
| [BP_PassportCheck](../../../../../docs/StudentVR/FruitDrama/BP_PassportCheck.md) | Назначьте пять отдельных кнопок с Single и общим Target. Сигнал Talk открывает проверку. После отметки пяти ошибок подтвердите регион на карте курком. |
| [BP_NovelPanel](../../../../../docs/StudentVR/FruitDrama/BP_NovelPanel.md) | Используйте два экземпляра для пролога и финала. Задайте два рисунка и текст каждого кадра. Включите IsActive у пролога. Signal показывает отложенную сцену. |

## Связи на карте

В Outliner откройте папку «Механики». Стрелка означает ссылку на другой экземпляр с префиксом T_. В Details выберите его пипеткой. Значения относятся к стенду и могут отличаться от Class Defaults.

| Экземпляр | Класс | Настройки и связи |
| --- | --- | --- |
| `T_Fruit0` | `BP_FruitClue` | AfterIntro = True, Target → T_Page0 |
| `T_Page0` | `BP_EvidencePage` | DisplayText = Яблоко, ItemID = Apple, Target → T_Talk |
| `T_Fruit1` | `BP_FruitClue` | AfterIntro = True, Target → T_Page1 |
| `T_Page1` | `BP_EvidencePage` | DisplayText = Груша, ItemID = Pear, Target → T_Talk |
| `T_Fruit2` | `BP_FruitClue` | AfterIntro = True, Target → T_Page2 |
| `T_Page2` | `BP_EvidencePage` | DisplayText = Слива, ItemID = Plum, Target → T_Talk |
| `T_Book` | `BP_PalmBook` | Page1 → T_Page0, Page2 → T_Page1, Page3 → T_Page2 |
| `T_Talk` | `BP_CucumberTalk` | Target → T_Check |
| `T_Intro` | `BP_NovelPanel` | IsActive = True, OpeningLine = Пропала улика, ClosingLine = Найдите свидетеля, Target → T_Talk, StartsInvestigation = True, Clue1 → T_Fruit0, Clue2 → T_Fruit1, Clue3 → T_Fruit2 |
| `T_Outro` | `BP_NovelPanel` | IsActive = False, OpeningLine = Подлог раскрыт, ClosingLine = Дело закрыто, Target → T_End, StartsInvestigation = False |
| `T_Error0` | `BP_StoryButton` | Target → T_Check, ItemID = None, Single = True |
| `T_Error1` | `BP_StoryButton` | Target → T_Check, ItemID = None, Single = True |
| `T_Error2` | `BP_StoryButton` | Target → T_Check, ItemID = None, Single = True |
| `T_Error3` | `BP_StoryButton` | Target → T_Check, ItemID = None, Single = True |
| `T_Error4` | `BP_StoryButton` | Target → T_Check, ItemID = None, Single = True |
| `T_Check` | `BP_PassportCheck` | Talk → T_Talk, Target → T_Outro |
| `T_End` | `BP_ResultScreen` | DisplayText = Дело закрыто |

## Приёмка

До подбора карточка отсутствует. Слива вызывает отказ без продвижения. Повторный выбор одного поля не заменяет остальные четыре.

Вернитесь в оранжевый круг «Сначала» за точкой старта и повторите проверку. Бирюзовый круг открывает меню. При замене моделей сначала проверьте размеры Body, положение Grip и UsePoint. Поля для звуков, эффектов и собственных моделей заполняет команда.
