# Фотография-улика · `BP_EvidencePhoto`

[К справочнику](../README.md) · Детектив и доска улик

Положите фотографию на стене или столе. По умолчанию используется `ItemID = Photo`. У предмета сохраняются просмотр и захват из [BP_Readable](../Common/BP_Readable.md). Для доски подберите совпадающий `AcceptedID`.

## Как оформить

Снимок для просмотра — `Image`, модель отпечатка — `Visual`, подпись — `DisplayText`.

## Структура

**Родитель** — [BP_Readable](../Common/BP_Readable.md). Ассет в Content Browser — `Content/StudentVR/Detective/BP_EvidencePhoto`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`
- **BP_HandItem** — `Grip`
- **BP_Readable** — `Page`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `ItemID` | Photo |

Игровые события наследуются от [BP_Readable](../Common/BP_Readable.md). Откройте родительский Blueprint, чтобы проследить цепочку узлов.

## Проверка в VR

Возьмите фото, откройте его курком и отпустите в подходящей ячейке доски.
