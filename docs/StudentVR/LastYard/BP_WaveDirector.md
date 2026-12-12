# Организатор волн · `BP_WaveDirector`

[К справочнику](../README.md) · Последний двор

Поставьте один экземпляр на уровень. Он наследует правила [BP_YardState](BP_YardState.md) и задаёт [BP_Zombie](BP_Zombie.md) как класс противника. Свяжите укрытие с директором.

## Как оформить

Для своего вида противника создайте дочерний Blueprint от [BP_Zombie](BP_Zombie.md) и выберите его в `ProductClass`. Укажите точки появления по краям игровой зоны.

## Структура

**Родитель** — [BP_YardState](BP_YardState.md). Ассет в Content Browser — `Content/StudentVR/LastYard/BP_WaveDirector`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `ProductClass` | BP_Zombie |

Игровые события наследуются от [BP_YardState](BP_YardState.md). Откройте родительский Blueprint, чтобы проследить цепочку узлов.

## Проверка в VR

Запустите уровень с двумя точками появления. Проверьте первую волну и счётчик оставшихся противников.
