# Тени отеля «Беркли»

[К проектам](../README.md) · [Управление](../Movement/GDD_Movement.md) · [Стенд](../TestMaps/README.md)

## Задача игрока

Уложить ключ в багаж, открыть номер и ввести комбинацию сейфа.

## Как пройти стенд `TestVR_BerkeleyHotel`

Возьмите и отпустите ключ. Первым курком у заполненной ячейки прочтите подпись, вторым достаньте ключ. Откройте дверь справа, потяните ящик, прочтите записку. Нажмите диск и наберите 2, 0, 3 с подтверждением каждой цифры.

## Правила и подключение

Три поля Place у BP_Luggage определяют места. Автоматическая укладка при первом отпускании показана на ключе. Другой предмет можно отпустить над свободной ячейкой. Для мебели используйте BP_SlideBox и BP_Door с отключённым Locked, назначив собственные размеры.

## Модели, интерфейс и звук

У замка вращается диск на панели сейфа. Для вращения в обе стороны предусмотрены отдельные кнопки плюс и минус, для фиксации цифры — Ввод. Выберите Code1…Code3. Десять меток находятся на DialPivot. Текущая цифра также выводится над диском. Список задач привязан к камере.

## Что делает каждый класс

| Blueprint | Поведение и настройка |
| --- | --- |
| [BP_LuggageSlot](../../../../../docs/StudentVR/BerkeleyHotel/BP_LuggageSlot.md) | Отпустите предмет над ячейкой. Курок показывает подпись из DisplayText предмета. Второй курок выкладывает его рядом. |
| [BP_Luggage](../../../../../docs/StudentVR/BerkeleyHotel/BP_Luggage.md) | При сигнале от найденного предмета выбрать первую свободную ячейку. Для ручного складывания используйте ячейку напрямую. |
| [BP_HotelKey](../../../../../docs/StudentVR/BerkeleyHotel/BP_HotelKey.md) | Первое отпускание направляет ключ в свободную ячейку. Повторное позволяет использовать ключ без автоматического возврата. |
| [BP_HotelTasks](../../../../../docs/StudentVR/BerkeleyHotel/BP_HotelTasks.md) | Показывает активную цель и отметки завершённых задач в верхней правой области взгляда. Входы этапов привяжите к ячейкам, двери и сейфу. |
| [BP_HotelSafe](../../../../../docs/StudentVR/BerkeleyHotel/BP_HotelSafe.md) | Курок открывает диск. Подключите три кнопки с ItemID Left, Right и Confirm. Выставьте цифру и подтвердите. Ошибка начинает ввод заново. |

## Связи на карте

В Outliner откройте папку «Механики». Стрелка означает ссылку на другой экземпляр с префиксом T_. В Details выберите его пипеткой. Значения относятся к стенду и могут отличаться от Class Defaults.

| Экземпляр | Класс | Настройки и связи |
| --- | --- | --- |
| `T_Key` | `BP_HotelKey` | Target → T_Bag, DisplayText = Ключ от номера |
| `T_Slot0` | `BP_LuggageSlot` | Target → T_Tasks |
| `T_Slot1` | `BP_LuggageSlot` | Target → T_Tasks |
| `T_Slot2` | `BP_LuggageSlot` | Target → T_Tasks |
| `T_Bag` | `BP_Luggage` | Place1 → T_Slot0, Place2 → T_Slot1, Place3 → T_Slot2 |
| `T_Drawer` | `BP_SlideBox` | DrawerItem → T_Note |
| `T_Note` | `BP_SafeNote` | DisplayText = Комбинация 2 0 3 |
| `T_Door` | `BP_Door` | Locked = True, OpenOnSignal = False, OpenAngle = -82.0 |
| `T_Route` | `BP_UnlockRoute` | DoorRef → T_Door, Target → T_Tasks |
| `T_Tasks` | `BP_HotelTasks` | DoorStep → T_Route, SafeStep → T_Safe |
| `T_Safe` | `BP_HotelSafe` | Target → T_Case, Tasks → T_Tasks |
| `T_Left` | `BP_StoryButton` | Target → T_Safe, ItemID = Left, Single = False |
| `T_Right` | `BP_StoryButton` | Target → T_Safe, ItemID = Right, Single = False |
| `T_Confirm` | `BP_StoryButton` | Target → T_Safe, ItemID = Confirm, Single = False |
| `T_Case` | `BP_HingedBox` | Inside → T_Content |
| `T_Content` | `BP_HandItem` | Значения класса |

## Приёмка

Заполненная ячейка не заменяет содержимое. Неправильное число сбрасывает комбинацию. Правильная последовательность разрешает открытие крышки. Отметки заданий видны сбоку.

Вернитесь в оранжевый круг «Сначала» за точкой старта и повторите проверку. Бирюзовый круг открывает меню. При замене моделей сначала проверьте размеры Body, положение Grip и UsePoint. Поля для звуков, эффектов и собственных моделей заполняет команда.
