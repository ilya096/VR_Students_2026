# Телефон с уликой-записью · `BP_EvidencePhone`

[К справочнику](../README.md) · Детектив и доска улик

Курок один раз создаёт улику из `ProductClass`, задаёт ей `ItemID = Recording` и посылает `Target` сигнал. Используйте класс предмета на основе [BP_VRObject](../Common/BP_VRObject.md).

## Как оформить

Телефон — `Visual`, аудиозапись — `Feedback`. Оформление выдаваемого предмета настраивайте в его классе.

## Структура

**Родитель** — [BP_Station](../Common/BP_Station.md). Ассет в Content Browser — `Content/StudentVR/Detective/BP_EvidencePhone`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `ProductClass` | BP_EvidencePhoto |
| `CanHandUse` | вкл. |

## Что происходит в Event Graph

| Событие | Действие |
| --- | --- |
| `Use` | Однократно выдаёт запись как переносимую улику и запускает воспроизведение. |

## Проверка в VR

Дважды нажмите на телефон. Должен появиться один предмет, который принимает ячейка `Recording`.
