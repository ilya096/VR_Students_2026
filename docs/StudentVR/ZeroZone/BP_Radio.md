# Радиоприёмник · `BP_Radio`

[К справочнику](../README.md) · Нулевая зона

Наследует включение и остановку записи у [BP_AudioPlayer](../Common/BP_AudioPlayer.md). Для участия в сцене аномалии добавьте этот экземпляр в `Sources`.

## Как оформить

Назначьте модель в `Visual` и свою запись в `Feedback`. Подберите громкость и пространственное затухание под комнату.

## Структура

**Родитель** — [BP_AudioPlayer](../Common/BP_AudioPlayer.md). Ассет в Content Browser — `Content/StudentVR/ZeroZone/BP_Radio`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`

Игровые события наследуются от [BP_AudioPlayer](../Common/BP_AudioPlayer.md). Откройте родительский Blueprint, чтобы проследить цепочку узлов.

## Проверка в VR

Запустите запись курком, остановите её и проверьте изменение состояния источника.
