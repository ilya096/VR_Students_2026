# Пакет удобрения · `BP_Fertilizer`

[К справочнику](../README.md) · Теплица

Возьмите пакет, коснитесь растения с `ItemID = Plant` и нажмите курок. Пакет передаёт сигнал как `Fertilizer` и используется повторно.

## Как оформить

Пакет — `Visual`. Подберите размер `Body`, чтобы пакет касался области растения при естественном движении.

## Структура

**Родитель** — [BP_HandItem](../Common/BP_HandItem.md). Ассет в Content Browser — `Content/StudentVR/Greenhouse/BP_Fertilizer`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`
- **BP_HandItem** — `Grip`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `ItemID` | Fertilizer |
| `CanHandUse` | вкл. |

## Что происходит в Event Graph

| Событие | Действие |
| --- | --- |
| `Use` | Ищет растение в зоне контакта и посылает ему сигнал удобрения. |

## Проверка в VR

Используйте пакет у [BP_QuestPlant](BP_QuestPlant.md). В игре должен установиться `Fertilized`, а пакет остаться в руке.
