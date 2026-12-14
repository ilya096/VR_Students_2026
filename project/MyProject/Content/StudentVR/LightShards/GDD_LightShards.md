# Осколки света

[К проектам](../README.md) · [Управление](../Movement/GDD_Movement.md) · [Стенд](../TestMaps/README.md)

## Задача игрока

Восстановить вазу и проверить проход посетителя.

## Как пройти стенд `TestVR_LightShards`

Нажмите три разных осколка. Возьмите клей, держите у вазы три секунды, затем дважды проведите тканью по поверхности и отпустите её. Справа понаблюдайте за дверью.

## Правила и подключение

Три кнопки заменяют сборку, которая у команды уже есть. Вместо них направьте завершение сборки в Signal у BP_VaseRepair. В GlueRef и ClothRef укажите именно рабочие экземпляры. Путь гостя проходит с двух сторон двери. Режим двери без замка.

## Модели, интерфейс и звук

У тюбика Visual и OpenTube отвечают за закрытый и открытый вид, CapOnTable за крышку. У вазы Whole — цельная модель, Shine — свет, Gleam — звук сияния. У BP_VisitorGate в Street поставьте зацикленный городской фон. Тиканье, фоновую дорожку и шаги назначайте на своей сцене.

## Что делает каждый класс

| Blueprint | Поведение и настройка |
| --- | --- |
| [BP_VaseRepair](../../../../../docs/StudentVR/LightShards/BP_VaseRepair.md) | Отправьте сигнал после сборки осколков. Удерживайте открытый клей у вазы без разрыва, затем дважды проведите салфеткой. До сборки клей не активируется. |
| [BP_GlueTube](../../../../../docs/StudentVR/LightShards/BP_GlueTube.md) | Закрытая модель в Visual, открытая в OpenTube. Назначьте отдельную крышку на столе. После разрешения сборки возьмите тюбик. |
| [BP_PolishCloth](../../../../../docs/StudentVR/LightShards/BP_PolishCloth.md) | После завершения полировки вернётся в стартовую точку, когда рука отпустит захват. |
| [BP_VisitorGate](../../../../../docs/StudentVR/LightShards/BP_VisitorGate.md) | Поместите точку на линии прохода. При приближении Visitor открывает DoorRef, при удалении закрывает. Street играет только у открытого прохода. |

## Связи на карте

В Outliner откройте папку «Механики». Стрелка означает ссылку на другой экземпляр с префиксом T_. В Details выберите его пипеткой. Значения относятся к стенду и могут отличаться от Class Defaults.

| Экземпляр | Класс | Настройки и связи |
| --- | --- | --- |
| `T_Shard0` | `BP_StoryButton` | Target → T_Join, ItemID = None, Single = True |
| `T_Shard1` | `BP_StoryButton` | Target → T_Join, ItemID = None, Single = True |
| `T_Shard2` | `BP_StoryButton` | Target → T_Join, ItemID = None, Single = True |
| `T_Join` | `BP_CountGate` | Capacity = 3, Target → T_Vase |
| `T_Glue` | `BP_GlueTube` | CapOnTable → T_Cap |
| `T_Cap` | `BP_Station` | Значения класса |
| `T_Vase` | `BP_VaseRepair` | GlueRef → T_Glue, ClothRef → T_Cloth, Target → T_End |
| `T_Cloth` | `BP_PolishCloth` | Значения класса |
| `T_Door` | `BP_Door` | Locked = False, OpenOnSignal = False, OpenAngle = -82.0 |
| `T_Guest` | `BP_RoamingActor` | PointOne → T_A, PointTwo → T_B |
| `T_Gate` | `BP_VisitorGate` | Visitor → T_Guest, DoorRef → T_Door |
| `T_End` | `BP_ResultScreen` | DisplayText = Ваза восстановлена |

## Приёмка

Ранний захват не открывает тюбик. Разрыв контакта обнуляет время. Ваза становится цельной, затем загорается. Ткань возвращается после отпускания.

Вернитесь в оранжевый круг «Сначала» за точкой старта и повторите проверку. Бирюзовый круг открывает меню. При замене моделей сначала проверьте размеры Body, положение Grip и UsePoint. Поля для звуков, эффектов и собственных моделей заполняет команда.
