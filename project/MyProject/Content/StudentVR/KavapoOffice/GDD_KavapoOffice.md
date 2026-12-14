# Офис Кавапо

[К проектам](../README.md) · [Управление](../Movement/GDD_Movement.md) · [Стенд](../TestMaps/README.md)

## Задача игрока

Последовательно убрать три зоны, включить свет и открыть выход.

## Как пройти стенд `TestVR_KavapoOffice`

Двигайтесь слева направо. На каждом пятне сделайте три движения шваброй. Включите лампу после мигания. Во второй половине каждой зоны дождитесь призрака и проверьте уже вымытое место.

## Правила и подключение

На стенде три комнаты представлены секциями одного зала. У первой BP_RoomChecklist включите IsActive, у следующих задайте PreviousRoom. Каждой назначьте SpotA, SpotB, Passage и Ghost. У дверей включите OpenOnSignal. Последняя цель ведёт к BP_LevelExit с RequiresSignal.

## Модели, интерфейс и звук

Пятна выделены контрастными дисками. На стенде рукоять находится в ладони, кромка EdgeSensor расположена ниже на 78 см. При замене модели подгоните Pole, Foot и EdgeSensor. Преследователь движется к игроку по прямой. Для разделённых стенами комнат задайте свободные маршруты.

## Что делает каждый класс

| Blueprint | Поведение и настройка |
| --- | --- |
| [BP_RoomChecklist](../../../../../docs/StudentVR/KavapoOffice/BP_RoomChecklist.md) | Пятна и мусор направляйте в Signal. При достижении Capacity разрешает следующую комнату, открывает дверь и передаёт сигнал. Активируйте IsActive только в первой комнате. |
| [BP_OfficeGhost](../../../../../docs/StudentVR/KavapoOffice/BP_OfficeGhost.md) | По приближении появляется, затем исчезает. Может снова загрязнить очищенное место. В финале включите FinalChase и задайте преследователя. |
| [BP_Flicker](../../../../../docs/StudentVR/KavapoOffice/BP_Flicker.md) | Курок включает свет. Через Interval лампа мигает и гаснет до следующего включения. |

## Связи на карте

В Outliner откройте папку «Механики». Стрелка означает ссылку на другой экземпляр с префиксом T_. В Details выберите его пипеткой. Значения относятся к стенду и могут отличаться от Class Defaults.

| Экземпляр | Класс | Настройки и связи |
| --- | --- | --- |
| `T_Mop` | `BP_SwipeTool` | Значения класса |
| `T_Note` | `BP_SafeNote` | DisplayText = Не оставляйте пятна |
| `T_Door0` | `BP_Door` | Locked = True, OpenOnSignal = True, OpenAngle = -82.0 |
| `T_Room1` | `BP_RoomChecklist` | Passage → T_Door0, IsActive = True, SpotA → T_A0, SpotB → T_B0, Ghost → T_Ghost0, Target → T_Room2 |
| `T_A0` | `BP_SweepSpot` | AcceptedID = Mop, Target → T_Room1 |
| `T_B0` | `BP_SweepSpot` | AcceptedID = Mop, Target → T_Room1 |
| `T_Ghost0` | `BP_OfficeGhost` | Room → T_Room1, Spot → T_A0, ZoneRadius = 62.0, FinalChase = False, Pursuer → T_Pursuer |
| `T_Door1` | `BP_Door` | Locked = True, OpenOnSignal = True, OpenAngle = -82.0 |
| `T_Room2` | `BP_RoomChecklist` | Passage → T_Door1, IsActive = False, SpotA → T_A1, SpotB → T_B1, Ghost → T_Ghost1, Target → T_Room3, PreviousRoom → T_Room1 |
| `T_A1` | `BP_SweepSpot` | AcceptedID = Mop, Target → T_Room2 |
| `T_B1` | `BP_SweepSpot` | AcceptedID = Mop, Target → T_Room2 |
| `T_Ghost1` | `BP_OfficeGhost` | Room → T_Room2, Spot → T_A1, ZoneRadius = 62.0, FinalChase = False, Pursuer → T_Pursuer |
| `T_Door2` | `BP_Door` | Locked = True, OpenOnSignal = True, OpenAngle = -82.0 |
| `T_Room3` | `BP_RoomChecklist` | Passage → T_Door2, IsActive = False, SpotA → T_A2, SpotB → T_B2, Ghost → T_Ghost2, Target → T_Exit, PreviousRoom → T_Room2 |
| `T_A2` | `BP_SweepSpot` | AcceptedID = Mop, Target → T_Room3 |
| `T_B2` | `BP_SweepSpot` | AcceptedID = Mop, Target → T_Room3 |
| `T_Ghost2` | `BP_OfficeGhost` | Room → T_Room3, Spot → T_A2, ZoneRadius = 62.0, FinalChase = True, Pursuer → T_Pursuer |
| `T_Light` | `BP_Flicker` | Значения класса |
| `T_Pursuer` | `BP_Chaser` | Target → T_Catch, ChaseSpeed = 28.0 |
| `T_Catch` | `BP_Hint` | DisplayText = Призрак рядом! |
| `T_Exit` | `BP_LevelExit` | NextMap = L_VRStart, RequiresSignal = True, ZoneRadius = 49.0, DisplayText = Выход |

## Приёмка

Следующая зона не доступна раньше предыдущей. Призрак может вернуть одно пятно. В финале появляется преследователь. После очистки трёх зон откроется выход за правой дверью.

Вернитесь в оранжевый круг «Сначала» за точкой старта и повторите проверку. Бирюзовый круг открывает меню. При замене моделей сначала проверьте размеры Body, положение Grip и UsePoint. Поля для звуков, эффектов и собственных моделей заполняет команда.
