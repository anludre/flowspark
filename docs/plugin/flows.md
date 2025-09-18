## Экранные пресеты и потоки (flows)

Набор референс‑потоков для e‑commerce: Catalog → PDP → Cart → Checkout → Success/Fail. Для каждого пресета указаны ключевые блоки, CTA и особенности раскладки для mobile/desktop.

### Сетки и авто‑размещение
- Desktop: 12‑column grid, контейнер по центру, стандартные gutter/margin; боковая колонка под сводку/CTA, контент — главная колонка.
- Mobile: 4‑column grid, единая колонка контента, sticky‑CTA внизу при необходимости.
- Везде: Auto Layout для блоков и карточек; отступы по `spacing` токенам; адаптивные размеры по брейкпоинтам `screens`.

### Catalog (Список товаров)
- Ключевые блоки:
  - Header/Nav, фильтры и сортировка
  - Grid: `Grids/ProductGrid` с `ProductTile` (изображение, название, цена, рейтинг, CTA Add to Cart)
  - Пагинация или Infinite Scroll, SEO‑текст (опционально)
- CTA:
  - На карточке: `Buttons/Primary` (Add to Cart)
  - В шапке/фильтрах: вторичные действия (`Buttons/Secondary`)
- Layout:
  - Desktop: 12‑col; фильтры слева (опц.), сетка 3–4 колонки; сводка корзины в шапке
  - Mobile: 4‑col; 2‑колоночная сетка карточек; фильтры в выезжающей панели
- Прототип:
  - Переход на PDP: `smart animate`, 200–300ms, ease‑out

### PDP (Карточка товара)
- Ключевые блоки:
  - `Gallery`, `PriceTag`, название, рейтинг, короткое описание
  - Выбор варианта/опций, количество
  - `DeliveryBlock`, доверительные индикаторы
- CTA:
  - `Buttons/Primary` — Add to Cart; `Buttons/Secondary` — Buy Now/Go to Cart
- Layout:
  - Desktop: 12‑col; галерея слева, инфо/CTA справа (2‑колоночный layout)
  - Mobile: 4‑col; галерея сверху, далее информация, sticky Add to Cart
- Прототип:
  - В корзину: `slide`, 200–300ms, ease‑out; состояния кнопки: hover/pressed/loading — spring

### Cart (Корзина)
- Ключевые блоки:
  - `CartLine` список, удаление/количество, промежуточные итоги
  - `PromoCode`, `DeliveryBlock` (если уместно)
  - Итоговая сумма
- CTA:
  - `Buttons/Primary` — Proceed to Checkout; `Buttons/Ghost` — Continue Shopping
- Layout:
  - Desktop: 12‑col; список слева, сводка и CTA справа в боковой колонке
  - Mobile: 4‑col; вертикальная лента, сводка и CTA внизу (sticky)
- Прототип:
  - Переход к Checkout: `fade`, 200–300ms, ease‑out

### Checkout (Оформление)
- Ключевые блоки:
  - `AddressForm`
  - `DeliveryBlock`
  - `PaymentMethods`
  - Order Summary (`PriceTag` агрегированный)
- CTA:
  - `Buttons/Primary` — Pay/Place Order
  - Вторичные: Apply Promo, Back to Cart
- Layout:
  - Desktop: 12‑col; форма в главной колонке, сводка/CTA в правой колонке
  - Mobile: 4‑col; пошаговая/вертикальная форма, sticky Pay CTA
- Прототип:
  - Success/Fail: `fade` или `smart animate`, 200–300ms, ease‑out

### Success / Fail (Результат)
- Success:
  - Ключевые блоки: подтверждение, номер заказа, резюме покупки, рекомендации
  - CTA: Continue Shopping, View Order
- Fail:
  - Ключевые блоки: сообщение об ошибке/отказе, причины/шаги решения
  - CTA: Retry Payment, Change Method
- Layout:
  - Desktop: 12‑col; контент по центру, компактная ширина
  - Mobile: 4‑col; вертикальная лента, крупные CTA
- Прототип:
  - Возврат в Catalog/Checkout: `slide` или `fade`, 200–300ms, ease‑out

### Общие заметки
- Все интерактивные инстансы должны иметь `data-testid`.
- Семантика цветов и состояний берётся из `semantics` для текущей темы (light/dark).
- Для micro‑interaction состояний (hover/pressed/loading) использовать spring‑анимации.


