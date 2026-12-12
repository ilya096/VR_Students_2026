# Кран для наполнения лейки · `BP_WaterTap`

[К справочнику](../README.md) · Общие объекты

Поставьте `Body` у струи или носика крана. При контакте лейка с `ItemID = WateringCan` получает сигнал наполнения.

## Как оформить

Модель крана — `Visual`, звук наполнения — `Feedback`.

## Структура

**Родитель** — [BP_Station](BP_Station.md). Ассет в Content Browser — `Content/StudentVR/Common/BP_WaterTap`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`

## Что происходит в Event Graph

| Событие | Действие |
| --- | --- |
| `Contact` | Наполняет лейку через Signal при контакте с краном. |

## Проверка в VR

Поднесите пустую лейку и проверьте, что её `Quantity` стало равно `Capacity`.
