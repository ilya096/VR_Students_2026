# Поясная корзина для цветов · `BP_FlowerBasket`

[К справочнику](../README.md) · Флора

Вариант [BP_Basket](../Debt/BP_Basket.md) принимает `Flower` и по умолчанию следует за игроком. Настройте `BeltOffset` так, чтобы рука доставала до зоны приёма и выдачи.

## Как оформить

Корзинка — `Visual`, размер приёма — `Body`.

## Структура

**Родитель** — [BP_Basket](../Debt/BP_Basket.md). Ассет в Content Browser — `Content/StudentVR/Flora/BP_FlowerBasket`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `FollowPlayer` | вкл. |
| `AllowedFirst` | Flower |
| `AllowedSecond` | Flower |

Игровые события наследуются от [BP_Basket](../Debt/BP_Basket.md). Откройте родительский Blueprint, чтобы проследить цепочку узлов.

## Проверка в VR

Положите два цветка на пояс, пройдите несколько шагов, достаньте цветы по одному.
