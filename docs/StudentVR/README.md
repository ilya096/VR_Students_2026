# StudentVR · справочник для дизайнера

Пакет для проектов на Unreal Engine 5.7 с **VR Template**. Здесь описаны 182 основных класса. Ещё девять [классов для стендов](../../project/MyProject/Content/StudentVR/TestMaps/Kit/README.md) показывают появляющиеся предметы и ответ котла.

**[ГДД всех проектов и общих систем](../../project/MyProject/Content/StudentVR/README.md)** объясняют правила игры, взаимодействия между объектами, последствия ошибок и условия завершения. Ниже у каждого раздела есть ссылка на соответствующий ГДД.

## Проверка MyProject в шлеме

Откройте [MyProject.uproject](../../project/MyProject/MyProject.uproject) в UE 5.7. На карте `L_VRStart` выберите **Play → VR Preview → Все проекты**. Нажмите курок над названием и отпустите. На каждом стенде правый стик отвечает за ходьбу, левый — за поворот. Круги возврата и повтора находятся за спиной при входе. [Сценарии для 31 карты](../../project/MyProject/Content/StudentVR/TestMaps/README.md). Кнопка «Начать игру» открывает `VRTemplateMap`.

## Перенос в другой проект

1. Закройте редактор и скопируйте [папку StudentVR](../../project/MyProject/Content/StudentVR/) в `Content` своего проекта с VR Template. Проверьте путь к двери — `Content/StudentVR/Common/BP_Door.uasset`.
2. Откройте игровую карту с `Player Start` и полом с коллизией. В **World Settings → GameMode Override** выберите [BP_StudentVRGameMode](Movement/BP_StudentVRGameMode.md). Если у проекта уже свой режим игры, назначьте в нём **Default Pawn Class** равным [BP_SmoothVRPawn](Movement/BP_SmoothVRPawn.md). На карте меню `L_VRStart` сохраните `BP_StartMenuGameMode`.
3. В **Project Settings** найдите **Default Mapping Contexts** для Enhanced Input. Включите **Enable Default Mapping Contexts**, если параметр выключен. Добавьте `IMC_SmoothWalk` из `StudentVR/Movement` с приоритетом **1** и флагом **Add Immediately**. Остальные строки нужны для рук, меню и поворота. Перезапустите редактор и откройте **VR Preview**.
4. Правый стик перемещает игрока относительно взгляда, левый выполняет поворот. Захват берёт предмет. Курок руки использует удерживаемый предмет или доступную точку рядом со свободной рукой.

[Русские надписи](../../project/MyProject/Content/StudentVR/Fonts/README.md) уже настроены в `BP_VRObject → Caption`. При переносе оставьте папку `StudentVR/Fonts` рядом с `Common`.

## Старт через VR-меню

В **Project Settings → Maps & Modes** укажите `L_VRStart` в полях **Editor Startup Map** и **Game Default Map**. В [WBP_StartMenu](StartMenu/WBP_StartMenu.md) выберите свою игровую карту в **Class Defaults → Gameplay Map**. Для пробы откройте `L_VRStart` и запустите **VR Preview**. Кнопки нажимаются курком любой руки.

## Первый объект на карте

Поставьте рядом [дверь](Common/BP_Door.md) и [ключ](Common/BP_Key.md). Задайте `RequiredKeyID` двери и `KeyID` ключа одно имя, например `RoomA`. У двери включите `Locked`. Назначьте полотно в `DoorMesh`, ручку в `HandleMesh` и модель ключа в `Visual`. В VR поднесите захваченный ключ к `LockZone` и потяните за ручку.

## Где менять оформление и связи

Для серии одинаковых объектов создайте дочерний Blueprint и задайте модель, звук и параметры в нём. Для разовой настройки выберите конкретный экземпляр на уровне и откройте **Details**. Подбирайте коллизию после установки модели. В пустом слоте модели предмет может быть невидимым, хотя зона взаимодействия уже работает.

| Что вы хотите изменить | Где это сделать |
| --- | --- |
| Вид предмета | Обычно **Components → Visual → Static Mesh**. Отдельные детали и скелетные модели указаны на странице класса. Материалы назначаются в **Materials** выбранного меша. |
| Захват и доступ рукой | `Body` задаёт физическую область предмета. `Grip` отвечает за захват. `UsePoint` задаёт цель курка свободной руки. У двери для ручки и замка есть собственные зоны. |
| Звук, надпись или эффект | Выберите `Feedback → Sound` для звука и `Caption` для положения надписи. Специальные слоты указаны у класса, например `Ring` телефона, `Snow` погоды и `BlotMaterial` банки краски. |
| Следующее действие в квесте | В **Details** отправителя выберите `Target` и укажите пипеткой получателя на уровне. Его граф обрабатывает событие `Signal`. Для группы используйте [BP_SignalGroup](Common/BP_SignalGroup.md), для связи с существующим событием команды — [BP_EventRelay](Common/BP_EventRelay.md). |
| Свой вариант создаваемого предмета | Настройте дочерний Blueprint предмета и назначьте его в `ProductClass` генератора, грядки или другого выдающего объекта. Размещённые вручную экземпляры и создаваемые игрой предметы настраиваются отдельно. |

Значения в таблицах даны для нового экземпляра класса. Поля текущего состояния, например `Held`, `CurrentAngle` или `PendingParcel`, удобно наблюдать во время игры через **Debug Filter** редактора Blueprint. На страницах дочерних классов есть ссылки на родителя с описанием общей логики.

## Найти класс

### Стартовое меню · `StartMenu`

[ГДД системы · правила и проверка в игре](../../project/MyProject/Content/StudentVR/StartMenu/GDD_StartMenu.md)

- [Стартовый экран, кнопки и выбор карты · WBP_StartMenu](StartMenu/WBP_StartMenu.md)
- [Камера, панель и два указателя · BP_StartMenuPawn](StartMenu/BP_StartMenuPawn.md)
- [Режим стартовой карты · BP_StartMenuGameMode](StartMenu/BP_StartMenuGameMode.md)

### Общие объекты · `Common`

[ГДД системы · правила и проверка в игре](../../project/MyProject/Content/StudentVR/Common/GDD_Common.md)

Начните с двери и ключа. Для последовательности заданий используйте Target, BP_CountGate и BP_SignalGroup.

- [Общий актор взаимодействия · BP_VRObject](Common/BP_VRObject.md)
- [Стационарная точка · BP_Station](Common/BP_Station.md)
- [Предмет, который можно брать рукой · BP_HandItem](Common/BP_HandItem.md)
- [Ручной фонарик · BP_Flashlight](Common/BP_Flashlight.md)
- [Ключ от двери · BP_Key](Common/BP_Key.md)
- [Дверь с ручкой и замком · BP_Door](Common/BP_Door.md)
- [Вызов события в готовом Blueprint · BP_EventRelay](Common/BP_EventRelay.md)
- [Один сигнал для нескольких объектов · BP_SignalGroup](Common/BP_SignalGroup.md)
- [Условие по числу действий · BP_CountGate](Common/BP_CountGate.md)
- [Текстовая подсказка · BP_Hint](Common/BP_Hint.md)
- [Зона перехода на карту · BP_LevelExit](Common/BP_LevelExit.md)
- [Итог перед игроком · BP_ResultScreen](Common/BP_ResultScreen.md)
- [Переход внутри уровня · BP_TeleportAnchor](Common/BP_TeleportAnchor.md)
- [Читаемый предмет · BP_Readable](Common/BP_Readable.md)
- [Выключатель или настольная лампа · BP_LightSwitch](Common/BP_LightSwitch.md)
- [Проигрыватель записи · BP_AudioPlayer](Common/BP_AudioPlayer.md)
- [Бытовой физический предмет · BP_PhysicsProp](Common/BP_PhysicsProp.md)
- [Кран для наполнения лейки · BP_WaterTap](Common/BP_WaterTap.md)
- [Переносимая лейка · BP_WateringCan](Common/BP_WateringCan.md)

### Ходьба и руки в VR · `Movement`

[ГДД системы · правила и проверка в игре](../../project/MyProject/Content/StudentVR/Movement/GDD_Movement.md)

Выберите режим игры на карте, затем подключите контекст ввода. У персонажа можно менять скорость ходьбы и радиус взаимодействия.

- [VR-персонаж с ходьбой стиком · BP_SmoothVRPawn](Movement/BP_SmoothVRPawn.md)
- [Режим игры с нужным VR-персонажем · BP_StudentVRGameMode](Movement/BP_StudentVRGameMode.md)

### Киберинженер · `Cyberengineer`

[ГДД проекта · правила и проверка в игре](../../project/MyProject/Content/StudentVR/Cyberengineer/GDD_Cyberengineer.md)

Письмо запускает заявку. На рабочем месте расставьте кресло, ящик и отдельные ячейки инструментов. Результат ремонта передаётся из системы команды.

- [Панель заявок на ремонт · BP_JobMail](Cyberengineer/BP_JobMail.md)
- [Рабочее кресло · BP_WorkSeat](Cyberengineer/BP_WorkSeat.md)
- [Ящик с сеткой хранения · BP_Toolbox](Cyberengineer/BP_Toolbox.md)
- [Одна ячейка ящика · BP_ToolSlot](Cyberengineer/BP_ToolSlot.md)

### Ингредиенты, корзина и котёл · `Debt`

[ГДД проекта · правила и проверка в игре](../../project/MyProject/Content/StudentVR/Debt/GDD_Debt.md)

Разместите ингредиенты и корзину. Свяжите две кнопки меню с котлом, а котёл — с событиями приготовления и употребления в проекте команды.

- [Ингредиент для корзины · BP_Ingredient](Debt/BP_Ingredient.md)
- [Корзина с выдачей предметов · BP_Basket](Debt/BP_Basket.md)
- [Готовое зелье · BP_Potion](Debt/BP_Potion.md)
- [VR-меню готового котла · BP_CauldronVR](Debt/BP_CauldronVR.md)
- [Кнопка выбора у котла · BP_CauldronOption](Debt/BP_CauldronOption.md)

### Детектив и доска улик · `Detective`

[ГДД проекта · правила и проверка в игре](../../project/MyProject/Content/StudentVR/Detective/GDD_Detective.md)

Укажите тип каждой улики и совпадающий тип ячейки. Для переноса между картами назначьте специальный Game Instance.

- [Фотография-улика · BP_EvidencePhoto](Detective/BP_EvidencePhoto.md)
- [Телефон с уликой-записью · BP_EvidencePhone](Detective/BP_EvidencePhone.md)
- [Место улики на доске · BP_EvidenceSocket](Detective/BP_EvidenceSocket.md)
- [Линия между двумя уликами · BP_ClueLink](Detective/BP_ClueLink.md)
- [Сбор и перенос улик внутри карты · BP_EvidenceCarrier](Detective/BP_EvidenceCarrier.md)
- [Перенос улик при смене карты · BP_EvidenceMapGate](Detective/BP_EvidenceMapGate.md)
- [Данные улик между картами · BP_EvidenceTravelState](Detective/BP_EvidenceTravelState.md)

### Флора · `Flora`

[ГДД проекта · правила и проверка в игре](../../project/MyProject/Content/StudentVR/Flora/GDD_Flora.md)

Свяжите траву с грядкой. После скоса посадите семя, полейте, соберите цветок и обменяйте его у фермера или на столе.

- [Семечко для посадки · BP_Seed](Flora/BP_Seed.md)
- [Грядка с ростом и сбором · BP_GardenBed](Flora/BP_GardenBed.md)
- [Срываемый цветок · BP_Flower](Flora/BP_Flower.md)
- [Коса с прочностью · BP_Scythe](Flora/BP_Scythe.md)
- [Скашиваемая трава · BP_GrassPatch](Flora/BP_GrassPatch.md)
- [Лейка на четыре грядки · BP_FourUseCan](Flora/BP_FourUseCan.md)
- [Обмен цветка на два семени · BP_CraftingTable](Flora/BP_CraftingTable.md)
- [Обмен пяти цветов на косу · BP_Farmer](Flora/BP_Farmer.md)
- [Возврат инструментов на стол · BP_ToolBell](Flora/BP_ToolBell.md)
- [Поясная корзина для цветов · BP_FlowerBasket](Flora/BP_FlowerBasket.md)

### Сад · `Garden`

[ГДД проекта · правила и проверка в игре](../../project/MyProject/Content/StudentVR/Garden/GDD_Garden.md)

Сопоставьте землю и платформы по ID. Четыре платформы могут отправлять сигналы одному счётчику. Для веток поставьте отдельный счётчик.

- [Цветок со случайным числом поливов · BP_ThirstyFlower](Garden/BP_ThirstyFlower.md)
- [Образец земли · BP_Soil](Garden/BP_Soil.md)
- [Место для подбора земли · BP_SoilPlatform](Garden/BP_SoilPlatform.md)
- [Ветка над цветком · BP_Branch](Garden/BP_Branch.md)

### Теплица · `Greenhouse`

[ГДД проекта · правила и проверка в игре](../../project/MyProject/Content/StudentVR/Greenhouse/GDD_Greenhouse.md)

Свяжите очки со скрытой подсказкой. У растения отдельно отмечаются полив и удобрение, после обоих действий можно открыть продолжение.

- [Нужное растение в теплице · BP_QuestPlant](Greenhouse/BP_QuestPlant.md)
- [Пакет удобрения · BP_Fertilizer](Greenhouse/BP_Fertilizer.md)
- [Очки для скрытых надписей · BP_Glasses](Greenhouse/BP_Glasses.md)
- [Надпись, видимая в очках · BP_HiddenClue](Greenhouse/BP_HiddenClue.md)

### Последняя станция · `LastStation`

[ГДД проекта · правила и проверка в игре](../../project/MyProject/Content/StudentVR/LastStation/GDD_LastStation.md)

Оформите каждый вход отдельно и задайте, куда ведут верный и ошибочный выбор.

- [Посадка в поезд · BP_TrainEntrance](LastStation/BP_TrainEntrance.md)

### Последний двор · `LastYard`

[ГДД проекта · правила и проверка в игре](../../project/MyProject/Content/StudentVR/LastYard/GDD_LastYard.md)

Поставьте один директор волн, назначьте точки появления, свяжите с ним укрытие и разместите припасы и панель состояния.

- [Состояние обороны двора · BP_YardState](LastYard/BP_YardState.md)
- [Организатор волн · BP_WaveDirector](LastYard/BP_WaveDirector.md)
- [Противник во дворе · BP_Zombie](LastYard/BP_Zombie.md)
- [Игровой бластер · BP_Blaster](LastYard/BP_Blaster.md)
- [Съёмный игровой магазин · BP_Magazine](LastYard/BP_Magazine.md)
- [Подбираемые припасы · BP_AmmoPickup](LastYard/BP_AmmoPickup.md)
- [Ящик снабжения · BP_AmmoCrate](LastYard/BP_AmmoCrate.md)
- [Укрытие между волнами · BP_Shelter](LastYard/BP_Shelter.md)
- [Панель состояния двора · BP_StatusPanel](LastYard/BP_StatusPanel.md)

### Морок · `Morok`

[ГДД проекта · правила и проверка в игре](../../project/MyProject/Content/StudentVR/Morok/GDD_Morok.md)

Разложите банки с разными материалами декалей и поставьте холст. Игрок набирает краску кистью и ведёт ею по поверхности.

- [Банка с краской · BP_PaintPot](Morok/BP_PaintPot.md)
- [Кисть для рисования · BP_Brush](Morok/BP_Brush.md)
- [Холст для мазков · BP_Canvas](Morok/BP_Canvas.md)
- [Художник у мольберта · BP_Painter](Morok/BP_Painter.md)

### Пункт выдачи заказов · `ParcelPoint`

[ГДД проекта · правила и проверка в игре](../../project/MyProject/Content/StudentVR/ParcelPoint/GDD_ParcelPoint.md)

Стойка связывает сканирование, посылку, подтверждение и телефон. Номера в очереди должны совпадать с ID коробок на полках.

- [Посылка с номером заказа · BP_Parcel](ParcelPoint/BP_Parcel.md)
- [Посетитель с заказом · BP_Visitor](ParcelPoint/BP_Visitor.md)
- [Странный посетитель · BP_StrangeVisitor](ParcelPoint/BP_StrangeVisitor.md)
- [Стойка выдачи · BP_OrderDesk](ParcelPoint/BP_OrderDesk.md)
- [Кнопка подтверждения выдачи · BP_ConfirmButton](ParcelPoint/BP_ConfirmButton.md)
- [Ручной сканер заказов · BP_Scanner](ParcelPoint/BP_Scanner.md)
- [Корзина возврата · BP_ReturnBin](ParcelPoint/BP_ReturnBin.md)
- [Место на полке · BP_ParcelShelf](ParcelPoint/BP_ParcelShelf.md)
- [Участок грязи · BP_Dirt](ParcelPoint/BP_Dirt.md)
- [Швабра · BP_Mop](ParcelPoint/BP_Mop.md)
- [Телефон смены · BP_ShiftPhone](ParcelPoint/BP_ShiftPhone.md)
- [Очередь посетителей · BP_VisitorSpawner](ParcelPoint/BP_VisitorSpawner.md)
- [Появление грязи · BP_DirtSpawner](ParcelPoint/BP_DirtSpawner.md)
- [Реплики посетителя · BP_Dialogue](ParcelPoint/BP_Dialogue.md)

### Остров сокровищ · `TreasureIsland`

[ГДД проекта · правила и проверка в игре](../../project/MyProject/Content/StudentVR/TreasureIsland/GDD_TreasureIsland.md)

Поставьте три разные реликвии. Назначьте сундук в Target алтаря и итоговый экран в Target сундука.

- [Реликвия — корона · BP_Relic](TreasureIsland/BP_Relic.md)
- [Реликвия — посох · BP_Staff](TreasureIsland/BP_Staff.md)
- [Реликвия — ожерелье · BP_Necklace](TreasureIsland/BP_Necklace.md)
- [Алтарь трёх реликвий · BP_RelicAltar](TreasureIsland/BP_RelicAltar.md)
- [Сундук с наградой · BP_TreasureChest](TreasureIsland/BP_TreasureChest.md)
- [Квестовый факел · BP_QuestTorch](TreasureIsland/BP_QuestTorch.md)

### Зимний лес · `WinterForest`

[ГДД проекта · правила и проверка в игре](../../project/MyProject/Content/StudentVR/WinterForest/GDD_WinterForest.md)

Свяжите еду и погоду с контроллером выживания. Цикл освещения управляет отдельным направленным светом.

- [Еда · BP_Food](WinterForest/BP_Food.md)
- [Инвентарь путешественника · BP_Inventory](WinterForest/BP_Inventory.md)
- [Голод, холод и здоровье · BP_Survival](WinterForest/BP_Survival.md)
- [Ясная погода и метель · BP_Weather](WinterForest/BP_Weather.md)
- [Цикл освещения · BP_DayNight](WinterForest/BP_DayNight.md)

### Покупатель зелья · `Witchconer`

[ГДД проекта · правила и проверка в игре](../../project/MyProject/Content/StudentVR/Witchconer/GDD_Witchconer.md)

Для заказа нужны покупатель и переносимое зелье с совпадающим ID. Поведение зелья описано в разделе Debt.

- [Покупатель зелья · BP_PotionCustomer](Witchconer/BP_PotionCustomer.md)

### Нулевая зона · `ZeroZone`

[ГДД проекта · правила и проверка в игре](../../project/MyProject/Content/StudentVR/ZeroZone/GDD_ZeroZone.md)

Заполните Sources у аномалии включаемыми объектами комнаты. Свяжите с ней укрытие, укажите сущность и точки встречи.

- [Газета · BP_Newspaper](ZeroZone/BP_Newspaper.md)
- [Записка · BP_Note](ZeroZone/BP_Note.md)
- [Объявление · BP_Notice](ZeroZone/BP_Notice.md)
- [Фотография · BP_Photo](ZeroZone/BP_Photo.md)
- [Настольная лампа · BP_DeskLamp](ZeroZone/BP_DeskLamp.md)
- [Радиоприёмник · BP_Radio](ZeroZone/BP_Radio.md)
- [Физическая кружка · BP_Cup](ZeroZone/BP_Cup.md)
- [Компьютер с экраном · BP_Computer](ZeroZone/BP_Computer.md)
- [Телефон со звонком и записью · BP_Phone](ZeroZone/BP_Phone.md)
- [Кнопка предохранителя · BP_FuseButton](ZeroZone/BP_FuseButton.md)
- [Щиток с кодом · BP_FusePanel](ZeroZone/BP_FusePanel.md)
- [Зона укрытия · BP_HidingPlace](ZeroZone/BP_HidingPlace.md)
- [Встреча с аномалией · BP_Anomaly](ZeroZone/BP_Anomaly.md)


### Дополнительные общие классы

- [BP_SafeNote](Common/BP_SafeNote.md) — Записка с возвратом
- [BP_SafeKey](Common/BP_SafeKey.md) — Ключ с возвратом
- [BP_SlideBox](Common/BP_SlideBox.md) — Выдвижной ящик
- [BP_HingedBox](Common/BP_HingedBox.md) — Крышка с защёлками
- [BP_UnlockRoute](Common/BP_UnlockRoute.md) — Событие отпирания
- [BP_SwipeTool](Common/BP_SwipeTool.md) — Рабочая кромка
- [BP_SweepSpot](Common/BP_SweepSpot.md) — Пятно со счётчиком
- [BP_StoryButton](Common/BP_StoryButton.md) — Кнопка действия
- [BP_ShowItem](Common/BP_ShowItem.md) — Предмет с условием
- [BP_RoamingActor](Common/BP_RoamingActor.md) — Движение между точками
- [BP_Chaser](Common/BP_Chaser.md) — Преследование

### Where Is Home

- [BP_HomeDeath](WhereIsHome/BP_HomeDeath.md) — Поражение в VR
- [BP_HomeKey](WhereIsHome/BP_HomeKey.md) — Подбор ключа стиком
- [WBP_GameOver](WhereIsHome/WBP_GameOver.md) — экран поражения

### Последняя ночь

- [BP_CaseDial](LastNight/BP_CaseDial.md) — Диск чемодана
- [BP_CaseCode](LastNight/BP_CaseCode.md) — Проверка комбинации
- [BP_CoverArt](LastNight/BP_CoverArt.md) — Картина с тайником

### Night Shift

- [BP_ServiceCart](NightShift/BP_ServiceCart.md) — Тележка уборщика
- [BP_GuideCat](NightShift/BP_GuideCat.md) — Подсказки кошки
- [BP_ShiftMop](NightShift/BP_ShiftMop.md) — Швабра с тележки

### Осколки света

- [BP_VaseRepair](LightShards/BP_VaseRepair.md) — Восстановление вазы
- [BP_GlueTube](LightShards/BP_GlueTube.md) — Клей с крышкой
- [BP_PolishCloth](LightShards/BP_PolishCloth.md) — Салфетка
- [BP_VisitorGate](LightShards/BP_VisitorGate.md) — Дверь для гостя

### Фруктовая драма

- [BP_PalmBook](FruitDrama/BP_PalmBook.md) — Блокнот в левой руке
- [BP_EvidencePage](FruitDrama/BP_EvidencePage.md) — Страница улики
- [BP_FruitClue](FruitDrama/BP_FruitClue.md) — Находка для блокнота
- [BP_CucumberTalk](FruitDrama/BP_CucumberTalk.md) — Допрос Огурца
- [BP_PassportCheck](FruitDrama/BP_PassportCheck.md) — Подделка паспорта
- [BP_NovelPanel](FruitDrama/BP_NovelPanel.md) — Иллюстрации и реплики

### Чайная забвения

- [BP_TeaGuest](TeaHouse/BP_TeaGuest.md) — Пять гостей
- [BP_TeaCup](TeaHouse/BP_TeaCup.md) — Чашка чая
- [BP_TeaPause](TeaHouse/BP_TeaPause.md) — Пауза смены

### Loss of Control

- [BP_LockedPrompt](LossOfControl/BP_LockedPrompt.md) — Подсказка у двери

### Хаос на ПВЗ

- [BP_QueueGuest](ParcelChaos/BP_QueueGuest.md) — Посетитель на свободном месте
- [BP_ShiftTotals](ParcelChaos/BP_ShiftTotals.md) — Итог смены

### Walt 7

- [BP_AnomalyCamera](Walt7/BP_AnomalyCamera.md) — Режим фотоаппарата

### Тайная лавка

- [BP_ShopBroom](SecretShop/BP_ShopBroom.md) — Метла
- [BP_HeavySeat](SecretShop/BP_HeavySeat.md) — Тяжёлое кресло
- [BP_WastePaper](SecretShop/BP_WastePaper.md) — Бумажный мусор

### Инспекция из загробного мира

- [BP_CofferLock](AfterlifeInspection/BP_CofferLock.md) — Замок сундука
- [BP_Sapphire](AfterlifeInspection/BP_Sapphire.md) — Парящий сапфир

### Последнее представление

- [BP_CircusStart](LastShow/BP_CircusStart.md) — Стол с запиской
- [BP_CircusMask](LastShow/BP_CircusMask.md) — Маска для стола
- [BP_MaskTable](LastShow/BP_MaskTable.md) — Стол сбора масок
- [BP_RestartShow](LastShow/BP_RestartShow.md) — Повтор после поимки

### Циклоп

- [BP_IslandHint](Cyclops/BP_IslandHint.md) — Действие рядом
- [BP_WanderingSheep](Cyclops/BP_WanderingSheep.md) — Овца на пастбище
- [BP_IslandHealth](Cyclops/BP_IslandHealth.md) — Сердца и голод
- [BP_CookedMeat](Cyclops/BP_CookedMeat.md) — Готовая еда
- [BP_IslandBasket](Cyclops/BP_IslandBasket.md) — Корзина шерсти
- [BP_Pottery](Cyclops/BP_Pottery.md) — Лепка кувшина
- [BP_Odysseus](Cyclops/BP_Odysseus.md) — Встреча с Одиссеем

### Take a look

- [BP_BeltControl](TakeALook/BP_BeltControl.md) — Лента с кнопкой
- [BP_SoftMonster](TakeALook/BP_SoftMonster.md) — Захват персонажа
- [BP_HandPointer](TakeALook/BP_HandPointer.md) — Указка

### Офис Кавапо

- [BP_RoomChecklist](KavapoOffice/BP_RoomChecklist.md) — Уборка комнаты
- [BP_OfficeGhost](KavapoOffice/BP_OfficeGhost.md) — Призрак в комнате
- [BP_Flicker](KavapoOffice/BP_Flicker.md) — Мигающая лампа

### Дело №27

- [BP_CasePhone](Case27/BP_CasePhone.md) — Звонок сестры
- [BP_CaseFile](Case27/BP_CaseFile.md) — Папка дела
- [BP_CaseCard](Case27/BP_CaseCard.md) — Карточка дела
- [BP_InspectedClue](Case27/BP_InspectedClue.md) — Осмотр улики
- [BP_CaseRecorder](Case27/BP_CaseRecorder.md) — Диктофон Антона
- [BP_CaseNotebook](Case27/BP_CaseNotebook.md) — Цели дела
- [BP_CaseSaucer](Case27/BP_CaseSaucer.md) — Блюдце над конвертом

### Тени отеля «Беркли»

- [BP_LuggageSlot](BerkeleyHotel/BP_LuggageSlot.md) — Ячейка багажа
- [BP_Luggage](BerkeleyHotel/BP_Luggage.md) — Багаж на три места
- [BP_HotelKey](BerkeleyHotel/BP_HotelKey.md) — Ключ от номера
- [BP_HotelTasks](BerkeleyHotel/BP_HotelTasks.md) — Список дел
- [BP_HotelSafe](BerkeleyHotel/BP_HotelSafe.md) — Круговой замок
