## Role → Figma Component: соответствия и fallback

Ниже — соглашения о сопоставлении семантических ролей (role) элементам библиотеки компонентов в Figma. Если точного соответствия нет, применяется описанный ниже fallback.

### Базовые соответствия (примеры)
- button/primary → `Buttons/Primary`
- button/secondary → `Buttons/Secondary`
- button/ghost → `Buttons/Ghost`
- cta/primary → `Buttons/Primary`
- cta/secondary → `Buttons/Secondary`
- icon/leading → `Icons/<name>` (вставляется слева от текста)
- icon/trailing → `Icons/<name>` (вставляется справа от текста)
- input/text → `Input/Text`
- input/password → `Input/Password`
- select/default → `Select/Default`
- checkbox/default → `Checkbox/Default`
- radio/default → `Radio/Default`
- switch/default → `Switch/Default`
- badge/info → `Badge/Info`
- badge/success → `Badge/Success`
- badge/warning → `Badge/Warning`
- badge/error → `Badge/Error`
- heading/h1 → `Typography/H1`
- heading/h2 → `Typography/H2`
- heading/h3 → `Typography/H3`
- text/body → `Typography/Body`
- text/caption → `Typography/Caption`
- card/default → `Card/Default`
- grid/products → `Grids/ProductGrid`
- list/cart → `Grids/CartList`
- product/tile → `ProductTile/Default`
- price/tag → `PriceTag/Default`
- rating/stars → `RatingStars/Default`
- gallery/images → `Gallery/Default`
- cart/line → `CartLine/Default`
- delivery/block → `DeliveryBlock/Default`
- promo/code → `PromoCode/Default`
- payment/methods → `PaymentMethods/Default`
- address/form → `AddressForm/Default`

### Варианты, состояния, пропсы
- variants: `size (sm/md/lg)`, `tone (primary/secondary/neutral)`, `style (solid/outline/ghost)` и др.
- states: `default`, `hover`, `pressed`, `focus`, `disabled`, `loading`, `error`.
- props: текст/лейблы, иконки, счётчики, выбранность, placeholder, значения, и т.д.
- data-testid: обязателен для каждого значимого инстанса.

### Fallback-поведение
1) Поиск точного варианта
- Если доступен компонент с нужными role и variant/state — используется он.

2) Деградация по вариантам
- Если точного варианта нет: сначала подбирается ближайший по `size`, затем по `tone`, затем по `style`.
- Пример: `button/primary size=md` → при отсутствии `md` берём `sm` или `lg` (по политике ближайшего размера); при отсутствии `primary` используем `neutral/secondary`.

3) Деградация до семейства компонента
- Если подходящего варианта нет, берётся базовый компонент семейства: `Buttons/Default`, `Input/Text`, `Card/Default` и т.п.

4) Деградация до примитивов
- Если в библиотеке нет нужного семейства: создаётся каркас на примитивах Figma (Frame + Text + Auto Layout) c привязкой к токенам `typography`, `color`, `spacing`, `radius`, `shadow` и семантике темы (light/dark).
- Иконки заменяются на placeholder `Icons/Placeholder` или текстовый маркер.

5) Роли без поддержки
- Для неизвестных `role` логируется предупреждение, элемент мапится на ближайшую семантику: текст → `Typography/Body`, блок → Frame с `Card/Default` стилем, интерактив → `Buttons/Default`.

6) Темы и локали
- Привязка цветов и состояний идёт через `semantics` для текущей темы (light/dark). Текст/лейблы — через `i18n` с `defaultLocale`.

7) data-testid
- Если в исходных данных отсутствует `data-testid`, он синтезируется из `role` и стабильного суффикса (например, `button__primary__1`).


