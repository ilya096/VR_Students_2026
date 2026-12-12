# Лейка на четыре грядки · `BP_FourUseCan`

[К справочнику](../README.md) · Флора

Вариант общей лейки для «Флоры». Ёмкость по умолчанию равна четырём поливам. Наполняется у [BP_WaterTap](../Common/BP_WaterTap.md), начальный запас задаётся через `Quantity`.

## Как оформить

Унаследованы `Visual`, `EmptyMesh`, `FullMesh` и `Feedback`. Модели назначайте в этом варианте лейки для проекта «Флора».

## Структура

**Родитель** — [BP_WateringCan](../Common/BP_WateringCan.md). Ассет в Content Browser — `Content/StudentVR/Flora/BP_FourUseCan`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`
- **BP_HandItem** — `Grip`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `Capacity` | 4 |

Игровые события наследуются от [BP_WateringCan](../Common/BP_WateringCan.md). Откройте родительский Blueprint, чтобы проследить цепочку узлов.

## Проверка в VR

Наполните лейку. Полейте четыре подготовленные грядки и попробуйте полить пятую до пополнения.
