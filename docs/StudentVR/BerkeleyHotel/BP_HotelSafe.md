# Круговой замок · `BP_HotelSafe`

[К справочнику](../README.md) · [ГДД](../../../project/MyProject/Content/StudentVR/BerkeleyHotel/GDD_BerkeleyHotel.md)

Курок открывает диск. Подключите три кнопки с ItemID Left, Right и Confirm. Выставьте цифру и подтвердите. Ошибка начинает ввод заново.

## Структура

Родитель [BP_Station](../Common/BP_Station.md). Путь в редакторе `Content/StudentVR/BerkeleyHotel/BP_HotelSafe`.

Для оформления используйте Visual, Caption и Feedback. Если действие вызывается свободной рукой, подведите UsePoint к поверхности модели и проверьте CanHandUse. Цели на карте назначайте у экземпляра через Details.

| Компонент | Тип | Родитель |
| --- | --- | --- |
| DialPivot | SceneComponent | Body |
| RoundDial | StaticMeshComponent | DialPivot |
| Number0 | TextRenderComponent | DialPivot |
| Number1 | TextRenderComponent | DialPivot |
| Number2 | TextRenderComponent | DialPivot |
| Number3 | TextRenderComponent | DialPivot |
| Number4 | TextRenderComponent | DialPivot |
| Number5 | TextRenderComponent | DialPivot |
| Number6 | TextRenderComponent | DialPivot |
| Number7 | TextRenderComponent | DialPivot |
| Number8 | TextRenderComponent | DialPivot |
| Number9 | TextRenderComponent | DialPivot |

**Значения у нового экземпляра**

`CanHandUse = true`.

## Параметры

| Поле | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| Code1 | int | 2 | Цифра комбинации от 0 до 9. |
| Code2 | int | 0 | Цифра комбинации от 0 до 9. |
| Code3 | int | 3 | Цифра комбинации от 0 до 9. |
| Tasks | BP_VRObject | — | Список дел для отметки о сейфе. |
| Selected | int | 0 | Текущая цифра. |

## События в Event Graph

| Событие | Что проверяет или меняет |
| --- | --- |
| StartObject | Начальная настройка при запуске уровня. |
| Use | Показать или убрать интерфейс замка. |
| Signal | Поворот по кругу и подтверждение. При ошибке сбрасывается вся последовательность. |

## Проверка на карте

В Outliner выберите `T_Safe`. Возьмите и отпустите ключ. Первым курком у заполненной ячейки прочтите подпись, вторым достаньте ключ. Откройте дверь справа, потяните ящик, прочтите записку. Нажмите диск и наберите 2, 0, 3 с подтверждением каждой цифры.

Заполненная ячейка не заменяет содержимое. Неправильное число сбрасывает комбинацию. Правильная последовательность разрешает открытие крышки. Отметки заданий видны сбоку.
