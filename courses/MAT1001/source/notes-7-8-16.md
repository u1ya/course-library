# 7.1 | Inverse Functions and Their Derivatives
One-to-one function · horizontal line test · inverse derivative

## One-to-One Functions, Domain, and Range
Function one-to-one принимает разные значения в разных точках. Только тогда на её образе определена однозначная inverse function. Область $f^{-1}$ равна образу f, образ $f^{-1}$ равен области f. Запись $f^{-1}$ не означает $1/f$.

Horizontal line test: каждая горизонтальная прямая пересекает график не более одного раза. Строгая monotonicity достаточна для invertibility. Чтобы обратить необратимую function, можно ограничить её область: для $x^2$ берут, например, $x\ge0$.

## Constructing an Inverse and Its Continuity
Реши $y=f(x)$ относительно x, затем переименуй переменные и укажи ограничения. Графики f и её обратной симметричны относительно $y=x$. Тождества $f^{-1}(f(x))=x$ и $f(f^{-1}(y))=y$ действуют на соответствующих областях.

Continuous строго monotonic function на интервале имеет continuous обратную на своём образе. Это важно для доказательства формулы derivative.

## Derivative of an Inverse Function
Если f differentiable около a, локально invertible и $f'(a)\ne0$, то $(f^{-1})'(f(a))=1/f'(a)$. В общем виде $(f^{-1})'(y)=1/f'(f^{-1}(y))$. Доказательство — differentiation $f(f^{-1}(y))=y$ или limit обратного difference quotient.

При $f'(a)=0$ формула не даёт конечную derivative. Пример: обратная к $x^3$ имеет vertical tangent в нуле.

## Inverse Derivative Without an Explicit Inverse
Для $f(x)=e^x+x^3+x$ derivative $e^x+3x^2+1>0$, значит f строго возрастает. При $f(0)=1$ получаем $(f^{-1})'(1)=1/f'(0)=1/2$. Выражать обратную через элементарные function не требуется.

# 7.2 | Natural Logarithms
Natural logarithm · logarithmic differentiation · logarithmic integrals

## Natural Logarithm: Definition and Properties
Для $x>0$ определяют $\ln x=\int_1^x dt/t$. Fundamental Theorem of Calculus даёт $(\ln x)'=1/x>0$: logarithm continuous и строго возрастает. $\ln1=0$, $\ln x\to+\infty$ при x→∞ и $\ln x\to-\infty$ при x→0 справа.

Законы: $\ln(ab)=\ln a+\ln b$, $\ln(a/b)=\ln a-\ln b$, $\ln(a^r)=r\ln a$ при положительных основаниях. Их можно доказать, сравнивая derivative и значение в одной точке. Число e определяется условием $\ln e=1$.

## Logarithmic Derivatives and Antiderivatives
При $u\ne0$: $(\ln|u|)'=u'/u$. Поэтому $\int u'/u\,dx=\ln|u|+C$ на интервале без нулей u. Модуль обязателен, когда аргумент может быть отрицательным. Logarithm размерной физической величины обычно требует отношения к выбранному эталону.

$\int\tan x\,dx=-\ln|\cos x|+C$, $\int\cot x\,dx=\ln|\sin x|+C$, $\int\sec x\,dx=\ln|\sec x+\tan x|+C$ и $\int\csc x\,dx=-\ln|\csc x+\cot x|+C$ на соответствующих интервалах.

## Logarithmic Differentiation
Для произведений, частных и переменных степеней возьми logarithm модуля y, упрости, дифференцируй и умножь на y. Например, $y=(x^2+1)^3/\sqrt{x}$ при $x>0$: $y'/y=6x/(x^2+1)-1/(2x)$.

Операции применяются там, где y не равен нулю; возможные нули исходной function проверяются отдельно. Правило $\ln(a+b)=\ln a+\ln b$ неверно.

# 7.3 | Exponential Functions
Exponential function · general powers · logarithms to base a

## The Exponential Function as the Inverse of ln
$e^x$ — inverse function к ln, определена для всех вещественных x, положительна и строго возрастает. Из формулы derivative обратной следует $(e^x)'=e^x$. Свойства: $e^{x+y}=e^xe^y$, $e^{-x}=1/e^x$, $e^0=1$.

Limit: $e^x\to\infty$ при x→∞ и $e^x\to0$ при x→−∞. Основные локальные limit $\lim_{x\to0}(e^x-1)/x=1$ и $\lim_{x\to0}\ln(1+x)/x=1$ следуют из derivative в нуле и единице.

## General Bases and Real Powers
При $a>0$ определяют $a^x=e^{x\ln a}$. Тогда $(a^x)'=a^x\ln a$, $\int a^x dx=a^x/\ln a+C$ при $a\ne1$. Для $0<a<1$ exponential function убывает; при a=1 постоянна.

$\log_a x=\ln x/\ln a$ при $a>0$, $a\ne1$, $x>0$; её derivative $1/(x\ln a)$. Для $x>0$ произвольная вещественная степень $x^r=e^{r\ln x}$ имеет derivative $rx^{r-1}$.

## Variable Powers
Для $y=u(x)^{v(x)}$ при $u>0$ получаем $y'=u^v[v'\ln u+v\,u'/u]$. Например, $(x^x)'=x^x(\ln x+1)$ при $x>0$. В $(e^x-1)^x$ область стандартного вещественного определения $x>0$.

## Exponential Growth and Compound Interest
Continuous начисление процентов описывается $A=Pe^{rt}$, где r — доля за единицу времени. При m начислениях за единицу $A=P(1+r/m)^{mt}$, limit при m→∞ даёт continuous формулу. В задачах нельзя подставлять 5 вместо 0.05 для пяти процентов.

# 7.5 | Indeterminate Forms and L’Hôpital’s Rule
L’Hôpital’s rule · indeterminate forms · exponential limits

## L’Hôpital’s Rule: Hypotheses
Пусть f и g differentiable в проколотой односторонней или двусторонней окрестности предельной точки, $g'\ne0$ там, и возникает 0/0 или $\infty/\infty$. Если существует конечный или бесконечный limit $f'/g'$, то при стандартных гипотезах L’Hôpital’s Rule исходное отношение имеет тот же limit. Аналогично для x→±∞.

Проверяй форму до каждого применения. Derivative частного не вычисляется: в правиле берут отношение derivative числителя и знаменателя. Если limit $f'/g'$ не существует, из этого нельзя заключить, что исходный limit тоже не существует.

## Transforming Other Indeterminate Forms
Для $0\cdot\infty$ перепиши произведение как отношение. Для $\infty-\infty$ используй общий знаменатель, сопряжённое или вынесение главного множителя. Для $1^\infty$, $0^0$, $\infty^0$ положи $y=u^v$ с $u>0$, найди limit $\ln y=v\ln u$, затем экспоненцируй.

Формы сами по себе не задают ответа. Например, степень $1^\infty$ может дать различные положительные limit в зависимости от rate of change основания и показателя.

## Worked Examples
$\lim_{x\to0}\frac{e^x-1}{x}=1$ после одного применения. Для $\lim_{x\to0}\frac{2x-\sin2x}{\tan3x-3x}$ первые ненулевые кубические члены дают $(4/3)/9=4/27$; тот же результат получается тремя последовательными применениями L’Hôpital’s Rule.

$\lim_{x\to-\infty}(1+1/x)^x=e$, поскольку $x\ln(1+1/x)\to1$ и основание положительно при достаточно больших отрицательных x. Важна именно отрицательная ветвь, а не подстановка отрицательного бесконечного числа.

## Checking the Result
После каждого differentiation снова проверь, остаётся ли допустимая indeterminate form. Иногда алгебра или fundamental trigonometric limit проще и прозрачнее. Правило нельзя применять к 1/0 или 0/1 как к indeterminate form.

## Cauchy’s Mean Value Theorem
Пусть f и g continuous на [a,b], differentiable на (a,b), а g' нигде не равна нулю внутри. Тогда g(b)−g(a)≠0 по Rolle, и существует $c\in(a,b)$, для которого $\frac{f'(c)}{g'(c)}=\frac{f(b)-f(a)}{g(b)-g(a)}$.

Для доказательства положи K=(f(b)−f(a))/(g(b)−g(a)) и h(x)=f(x)−f(a)−K(g(x)−g(a)). У h одинаковые нулевые endpoint values и выполнены hypotheses Rolle. Поэтому 0=h'(c)=f'(c)−Kg'(c), что даёт требуемое равенство.

При g(x)=x получается обычная Mean Value Theorem. В доказательстве L’Hôpital’s Rule для 0/0 theorem применяется между a и x; промежуточная c также стремится к a. Общая версия без деления записывается $[g(b)-g(a)]f'(c)=[f(b)-f(a)]g'(c)$ и не требует ненулевой g'.

# 7.8 | Relative Rates of Growth
Relative growth · little-o · big-O · growth hierarchy

## Comparing Rates of Growth
Говорят, что f растёт медленнее g при x→∞, если $f(x)/g(x)\to0$ при подходящих ненулевых знаменателях. Для положительных a,b,c имеем иерархию $\ln x\ll x^a\ll e^{bx}$, а также $(\ln x)^c\ll x^a$. Основание exponential function больше единицы существенно.

Limit $\ln x/x^a=0$ следует из L’Hôpital’s Rule. Для $x^a/e^{bx}$ также получаем 0; многократное differentiation напрямую удобно при целой степени, а общий случай обосновывается оценками или переходом к logarithm.

## Little-o and Big-O Notation
$f=o(g)$ при x→a означает $f/g\to0$ в соответствующей проколотой области. Запись $f=O(g)$ означает существование постоянных C и окрестности, где $|f|\le C|g|$. Из little-o следует big-O, обратное неверно.

Это определения относительно заданной предельной точки, которая может быть любым числом, включая 929 из экзамена. При x→∞ выражение $1/x-1/x^2$ не является $o(1/x)$: отношение стремится к 1, хотя оно $O(1/x)$.

## Local Expansions and Asymptotic Equivalence
Из $f(x)=1+2x+O(x^2)$ и continuity в нуле следует f(0)=1 и $[f(x)-f(0)]/x=2+O(x)\to2$. Поэтому f'(0)=2. Остаток O(x²), делённый на x, становится O(x), а не исчезает тождественно.

Полезные локальные эквиваленты: $\sin x\sim x$, $\tan x\sim x$, $e^x-1\sim x$, $\ln(1+x)\sim x$. Эквиваленты безопасно подставлять в произведения и отношения с соответствующими условиями; в разностях ведущие члены могут сократиться, и потребуется следующий порядок.

# 7.6 | Inverse Trigonometric Functions
Arcsine · arccosine · arctangent · inverse trigonometric integrals

## Principal Branches
Чтобы получить однозначные обратные, ограничивают исходные function. $\arcsin x\in[-\pi/2,\pi/2]$ при $x\in[-1,1]$; $\arccos x\in[0,\pi]$ при той же области. $\arctan x\in(-\pi/2,\pi/2)$ для всех вещественных x; $\operatorname{arccot}x\in(0,\pi)$ в принятой здесь ветви.

Для arcsec берут значения в $[0,\pi]\setminus\{\pi/2\}$, для arccsc в $[-\pi/2,\pi/2]\setminus\{0\}$, область обеих $|x|\ge1$. Всегда сверяй договорённость о ветви.

## Inverse Trigonometric Derivatives
- $(\arcsin x)'=1/\sqrt{1-x^2}$, $(\arccos x)'=-1/\sqrt{1-x^2}$ при $|x|<1$.
- $(\arctan x)'=1/(1+x^2)$, $(\operatorname{arccot}x)'=-1/(1+x^2)$.
- $(\operatorname{arcsec}x)'=1/(|x|\sqrt{x^2-1})$, $(\operatorname{arccsc}x)'=-1/(|x|\sqrt{x^2-1})$ при $|x|>1$.

Для сложного аргумента умножай на его derivative. Модуль x в derivative arcsec нельзя опускать на отрицательной ветви. Формулы следуют из implicit differentiation исходного тригонометрического равенства с выбором правильного знака корня.

## Inverse Trigonometric Antiderivatives
При $a>0$: $\int dx/\sqrt{a^2-x^2}=\arcsin(x/a)+C$, $\int dx/(a^2+x^2)=a^{-1}\arctan(x/a)+C$. Также $\int dx/[x\sqrt{x^2-a^2}]=a^{-1}\operatorname{arcsec}(|x|/a)+C$ на каждом допустимом интервале.

## Identities and Branch Restrictions
$\arcsin(\sin x)=x$ только в главном интервале; вне его результат сворачивается к principal branch. Для проверки составь прямоугольный треугольник и укажи знаки.

Если $x>1$, угол $\alpha=\arcsin(2x/(x^2+1))$ острый, а cosine равен $(x^2-1)/(x^2+1)$. Поэтому $\arctan((x^2-1)/(2x))=\pi/2-\alpha$, сумма из экзамена равна $\pi/2$.

# 8.2 | Integration by Parts
Integration by parts · repeated integration · cyclic integrals

## Integration by Parts: Formula and Choice of u and dv
Из $(uv)'=u'v+uv'$ следует $\int u\,dv=uv-\int v\,du$. Для definite integral: $\int_a^b u\,dv=[uv]_a^b-\int_a^b v\,du$. Выбирай u так, чтобы differentiation упрощало его, а dv имело доступную antiderivative.

Logarithm и inverse trigonometric function часто берут за u, polynomial полезно постепенно понижать по степени. Правило LIATE — эвристика выбора, а не теорема.

## Repeated Integration by Parts
$\int x e^x dx=xe^x-e^x+C$. Для $x^n e^x$ или polynomial с sine/cosine повторяй метод, пока polynomial не исчезнет. При каждом шаге следи за минусом перед новым integral.

## Cyclic Integrals
Пусть $I=\int e^{-x}\sin x\,dx$. Два применения по частям возвращают I; реши полученное линейное уравнение. Результат $I=-e^{-x}(\sin x+\cos x)/2+C$. Differentiation проверяет знак и коэффициент.

Для improper integral сначала применяй формулу на конечном безопасном отрезке, затем переходи к limit. Нельзя подставлять бесконечность в граничный член без вычисления соответствующего limit.

## Reduction Formulas
Выбор u и dv может выражать integral степени n через integral меньшей степени. После получения такой reduction formula отдельно проверяй начальные случаи и допустимые n; деление на выражение с n требует его ненулевого значения.

# 8.3 | Trigonometric Integrals
Powers of sine and cosine · tangent and secant · product-to-sum

## Powers of Sine and Cosine
В $\int\sin^m x\cos^n x\,dx$ при нечётном m сохрани один sin x для du, остальные замени через $1-\cos^2x$ и положи $u=\cos x$. При нечётном n сохрани cos x и используй $u=\sin x$.

Если обе степени чётные, используй $\sin^2x=(1-\cos2x)/2$, $\cos^2x=(1+\cos2x)/2$ и при необходимости повторяй понижение степени. Например, $\int\sin^2x\,dx=x/2-\sin2x/4+C$.

## Powers of Tangent and Secant
В $\int\tan^m x\sec^n x\,dx$ при положительном чётном n сохрани $\sec^2x\,dx$, остальное замени через $1+\tan^2x$, $u=\tan x$. При нечётном m и наличии множителя sec сохрани $\sec x\tan x\,dx$, используй $u=\sec x$ и $\tan^2x=\sec^2x-1$.

Другие сочетания могут требовать по частям или рекурсии. Аналогично для cot и csc, но $d(\cot x)=-\csc^2x\,dx$ и $d(\csc x)=-\csc x\cot x\,dx$, поэтому знаки меняются.

## Product-to-Sum Identities
Формулы: $\sin A\cos B=[\sin(A+B)+\sin(A-B)]/2$, $\cos A\cos B=[\cos(A-B)+\cos(A+B)]/2$, $\sin A\sin B=[\cos(A-B)-\cos(A+B)]/2$.

Например, $\cos2x\sin3x=(\sin5x+\sin x)/2$, integral $-\cos5x/10-\cos x/2+C$. Если после преобразования появляется нулевая частота, соответствующий член — постоянная, а не формула с делением на ноль.

# 8.4 | Trigonometric Substitutions
Trigonometric substitution · completing the square · back substitution

## Three Standard Trigonometric Substitutions
При $a>0$ для $\sqrt{a^2-x^2}$ выбирают $x=a\sin\theta$, $-\pi/2\le\theta\le\pi/2$; корень равен $a\cos\theta$. Для $\sqrt{a^2+x^2}$ выбирают $x=a\tan\theta$, $-\pi/2<\theta<\pi/2$; корень $a\sec\theta$.

Для $\sqrt{x^2-a^2}$ на положительной ветви $x\ge a$ используют $x=a\sec\theta$, $0\le\theta<\pi/2$, корень $a\tan\theta$. На отрицательной ветви потребуется другой допустимый интервал угла и контроль знаков.

## Differentials and Back Substitution
Одновременно замени x, dx и корень. После integration вырази угол или его trigonometric function через x с помощью треугольника и вернись к исходной переменной. Для definite integral можно перевести limit к углам и не возвращаться к x.

## Worked Example
$\int dx/\sqrt{1+x^2}$: положи $x=\tan\theta$, $dx=\sec^2\theta d\theta$. Integral становится $\int\sec\theta d\theta$, значит ответ $\ln|x+\sqrt{1+x^2}|+C$. Аргумент здесь положителен для любого вещественного x, но форма с модулем также корректна.

## Completing the Square
Выражение $x^2+4x+13=(x+2)^2+9$ приводит к $x+2=3\tan\theta$. Для $Ax^2+Bx+C$ сначала вынеси коэффициент и complete the square; неправильный знак меняет тип подстановки. Не заменяй $\sqrt{\sec^2\theta}$ на sec θ без выбранного интервала знака.

# 8.5 | Integration of Rational Functions by Partial Fractions
Partial fractions · repeated factors · irreducible quadratics

## Preparing a Rational Function
Если степень числителя не меньше степени знаменателя, сначала раздели polynomial. Для правильной дроби разложи знаменатель над вещественными числами на линейные и неприводимые квадратные множители.

Общий множитель можно сократить, сохраняя исключённые точки исходной области. Для antiderivative integration ведётся отдельно на интервалах, не пересекающих полюсы.

## Partial Fraction Decomposition
Для $(x-a)^m$ нужны все степени: $A_1/(x-a)+\cdots+A_m/(x-a)^m$. Для неприводимого $q(x)^m$ нужны $(B_jx+C_j)/q(x)^j$ при каждом j от 1 до m. Числитель над квадратным множителем должен быть общим линейным, даже если часть коэффициентов окажется нулём.

Умножь равенство на общий знаменатель и сравни коэффициенты либо подставь удобные x. Подстановка корней быстро даёт часть коэффициентов, но при кратных и квадратных множителях её может быть недостаточно.

## Integrating the Partial Fractions
Линейные знаменатели дают logarithm или отрицательные степени. Для квадратного q выдели в числителе множитель q' и остаток. Первая часть интегрируется как ln|q|; вторую сведи к arctangent completing the square либо используй другие подходящие методы для степеней q.

Пример из Final: $\frac{9x^2-3x+1}{x^2(x-1)}=\frac2x-\frac1{x^2}+\frac7{x-1}$. Antiderivative $2\ln|x|+1/x+7\ln|x-1|+C$ на каждом интервале, не содержащем 0 и 1.

# 8.7 | Numerical Integration
Midpoint rule · trapezoidal rule · Simpson’s rule · error bounds

## Midpoint, Trapezoidal, and Simpson’s Rules
Для h=(b−a)/n и $x_i=a+ih$:

- Midpoint: $M_n=h\sum_{i=1}^nf((x_{i-1}+x_i)/2)$.
- Trapezoidal: $T_n=\frac h2[f(x_0)+2f(x_1)+\cdots+2f(x_{n-1})+f(x_n)]$.
- Simpson: $S_n=\frac h3[f(x_0)+4f(x_1)+2f(x_2)+\cdots+4f(x_{n-1})+f(x_n)]$, где n обязательно чётно.

Число подотрезков n не равно числу узлов n+1. У Simpson’s Rule веса идут 1,4,2,4,…,2,4,1.

## Error Bounds
Если $|f''|\le K_2$ на [a,b], то $|I-M_n|\le K_2(b-a)^3/(24n^2)$ и $|I-T_n|\le K_2(b-a)^3/(12n^2)$. При $|f^{(4)}|\le K_4$ имеем $|I-S_n|\le K_4(b-a)^5/(180n^4)$ при нужной гладкости.

Чтобы обеспечить заданную точность, реши неравенство для n, округли вверх, а для Simpson’s Rule выбери следующее подходящее чётное n. Верхнюю границу derivative надо обосновать на всём отрезке.

## Error Signs and Comparison of Methods
Для concave up function трапеции дают завышение, середины — занижение. Для concave down наоборот. Трапеции и середины имеют одинаковый порядок ошибки O(n⁻²); нет общего правила, что трапеции лучше середин. Simpson’s Rule при достаточной гладкости имеет порядок O(n⁻⁴), но порядок не гарантирует строго меньшую фактическую ошибку для любой function и любого n.

У линейной function середины и трапеции точны, а Simpson’s Rule точен для polynomial до третьей степени включительно. Эти исключения полезны для проверки вычислений и интерпретации формулировки экзамена.

# 8.8 | Improper Integrals
Infinite intervals · singular integrands · comparison tests

## Improper Integrals as Limits
$\int_a^\infty f=\lim_{R\to\infty}\int_a^Rf$, если limit конечен. Аналогично для отрицательной бесконечности. Integral от −∞ до ∞ определяется суммой двух независимо сходящихся частей, разделённых конечной точкой.

При неограниченности у b: $\int_a^bf=\lim_{c\to b^-}\int_a^cf$. Для особенности внутри c требуется отдельная convergence обеих сторон. Компенсация бесконечностей не считается обычной convergence: симметрическое главное значение — другое понятие.

## p-Integrals
$\int_1^\infty x^{-p}dx$ converges тогда и только тогда, когда p>1. $\int_0^1x^{-p}dx$ converges тогда и только тогда, когда p<1. При p=1 в обоих случаях возникает logarithm divergence. Доказательство — вычисление antiderivative на конечном отрезке и соответствующего limit.

## Direct and Limit Comparison Tests
При $0\le f\le g$ на хвосте convergence integral g влечёт convergence integral f; divergence integral f влечёт divergence integral g. Обратные утверждения не следуют. Для предельного сравнения положительных function при $f/g\to L\in(0,\infty)$ обе converge или diverge одновременно.

Если $\int|f|$ converges, то $\int f$ converges абсолютно и, следовательно, converges. Convergence со сменой знака без абсолютной convergence возможна, поэтому положительные признаки нельзя применять без проверки знаков.

## Worked Example and Convergence Justification
$\int_2^\infty dx/[x\sqrt{x^2-1}]$: на x>1 antiderivative arcsec x или arccos(1/x). Ответ $\pi/2-\pi/3=\pi/6$. Дополнительно хвост сравним с $1/x^2$, что подтверждает convergence.

Сначала укажи все проблемные точки и разбей integral. Только затем вычисляй конечные integral и независимые limit. Не подставляй символ ∞ как число в обычное выражение.

# 16.1 | Solutions, Slope Fields, and Euler’s Method
First-order ODE · initial value problem · slope field · Euler method

## Solutions and Initial Value Problems
ODE первого порядка $y'=f(x,y)$ связывает неизвестную function и её first derivative. Решение на интервале — differentiable function, подстановка которой удовлетворяет уравнению во всех точках интервала. Initial value problem дополнительно задаёт $y(x_0)=y_0$.

Для проверки решения вычисли derivative, подставь её и саму function в ODE, проверь initial condition и интервал существования. Семейство с постоянной не всегда исчерпывает особые постоянные решения.

## Slope Fields
В каждой точке (x,y) нарисуй короткий отрезок slope f(x,y). Решения касаются этих отрезков. Нулевые slope лежат на множестве $f(x,y)=0$. Для $dx/dt=x^2-t$ поле симметрично по x, горизонтальные штрихи лежат на $t=x^2$, при t<0 все slope положительны.

Стандартная теорема существования: continuity f около начальной точки обеспечивает локальное решение. Continuity также $\partial f/\partial y$ в прямоугольной окрестности — достаточное условие локальной единственности. Если оно не выполнено, это ещё не доказывает неединственность.

## Euler’s Method
Для шага h: $x_{n+1}=x_n+h$, $y_{n+1}=y_n+h f(x_n,y_n)$. Каждый шаг продолжает текущую tangent line. Вычисляй slope в старой точке, а не в уже обновлённой x или y. При достаточно гладкой задаче глобальная ошибка на фиксированном интервале обычно O(h), локальная O(h²).

Для $y'=y$, y(0)=1, h=0.1: y₁=1.1, y₂=1.21. Это численные приближения к eˣ. Уменьшение шага обычно повышает точность, но stability и особые точки тоже важны.

## Integral Equation Form and Study Order
Initial value problem эквивалентна $y(x)=y_0+\int_{x_0}^x f(t,y(t))dt$ при соответствующей continuity. Differentiation даёт ODE, подстановка x=x₀ — initial condition.

Задание 18 отложено до 7.4 и 16.2. Там $y'=y^2(1+2x)$, y(−1)=1, h=0.5; сначала полезно освоить точное решение separation of variables, затем сравнивать его с Euler’s Method.

# 7.4 | Exponential Change and Separable Differential Equations
Separation of variables · exponential growth · cooling · logistic model

## Separation of Variables
Для $y'=g(x)h(y)$ на участке, где h(y) не равна нулю: $dy/h(y)=g(x)dx$. Проинтегрируй обе стороны, затем используй начальные данные и укажи интервал решения. Перед делением отдельно найди все equilibrium $h(y)=0$: иначе они потеряются.

Не каждое ODE разделяется. После формального разделения проверь ответ в исходном уравнении. При извлечении корней и экспоненцировании учитывай знаки и ограничения ветвей.

## Exponential Growth and Decay
$y'=ky$ даёт $y=y_0e^{k(t-t_0)}$, включая нулевое решение. При k>0 doubling time ln2/k; при k<0 half-life $-\ln2/k$. Relative rate y'/y постоянен при ненулевом y.

Newton’s Law of Cooling $T'=-k(T-T_a)$ с k>0 и постоянной температурой среды даёт $T=T_a+(T_0-T_a)e^{-kt}$. Используй разность с температурой среды, а не саму температуру.

## Logistic Growth
$P'=kP(1-P/K)$ при k,K>0 имеет equilibrium 0 и K. Для положительного начального значения решение $P=K/(1+Ae^{-kt})$, где $A=K/P_0-1$. На 0<P<K рост положителен, при P>K — отрицателен; для P₀>0 решение стремится к K в будущем.

Правая часть как function P максимальна при P=K/2 и равна kK/4. Для доли студентов p имеем K=1, наибольшую скорость распространения при p=1/2.

## Worked Example: An Initial Value Problem
$y'=-t(y-2)^2$, y(2)=3. После разделения $-1/(y-2)=-t^2/2+C$, поэтому $y=2+1/(t^2/2-1)$. Максимальный интервал с t=2 — $(\sqrt2,\infty)$; за полюсом нельзя продолжать эту начальную ветвь через особенность. Потерянное при делении equilibrium y=2 проверяется отдельно.

# 16.2 | First-Order Linear Equations
Standard linear form · integrating factor · general solution

## Standard Linear Form
Линейное уравнение имеет вид $y'+P(x)y=Q(x)$. Коэффициенты зависят только от независимой переменной, y и y' входят линейно. Уравнения с y², yy' или sin y в общем случае не линейны.

Если перед y' стоит a(x), сначала раздели на него на интервале, где $a(x)\ne0$. Точки нуля a требуют отдельного анализа и могут разделять интервалы существования решения.

## Integrating Factor
Положи $\mu(x)=e^{\int P(x)dx}$. Тогда $\mu'=P\mu$, и после умножения уравнения левая часть равна $(\mu y)'$. Получаем $\mu y=\int\mu Q\,dx+C$, откуда $y=\mu^{-1}(\int\mu Q\,dx+C)$.

Произвольный постоянный множитель в μ можно выбрать равным 1. Но знак при integration P и множитель перед Q терять нельзя. Формула возникает из Product Rule, а не из запоминания отдельного шаблона.

## Existence and Uniqueness
Если P и Q continuous на интервале I и $x_0\in I$, initial value problem имеет единственное решение на I. Удобная форма с условием: $y(x)=\mu(x)^{-1}[\mu(x_0)y_0+\int_{x_0}^x\mu(t)Q(t)dt]$.

## Worked Example
$y'+2y=e^x$, y(0)=1. Множитель e²ˣ даёт $(e^{2x}y)'=e^{3x}$, поэтому $y=e^x/3+Ce^{-2x}$. Из начальных данных C=2/3. Проверка: derivative плюс 2y равна eˣ, а в нуле получается 1.

Некоторые ODE одновременно линейны и разделяются; можно использовать любой корректный метод. Выбор метода не меняет необходимости указывать область решения.

# 16.3 | Applications
Mixing problems · resistance · variable volume · units

## Inflow–Outflow Balance
Для количества вещества S(t): $S'=\text{скорость входа}-\text{скорость выхода}$. При идеальном перемешивании концентрация в баке S/V совпадает с концентрацией выходящего раствора.

Если вход имеет расход rᵢ и концентрацию cᵢ, выход — расход rₒ, то $V(t)=V_0+(r_i-r_o)t$, $S'=r_ic_i-r_oS/V(t)$. Это linear ODE для S. Initial condition задаётся массой, а не концентрацией; перевод единиц обязателен.

## Physical Domain of the Model
Модель действует, пока V>0 и резервуар не переполнен. При положительном чистом притоке $t_{full}=(V_{max}-V_0)/(r_i-r_o)$. При оттоке больше притока бак опустеет за $V_0/(r_o-r_i)$; нельзя продолжать физическую модель через V=0.

Для Final №12: V=50+2t литров, $S'=4-2S/(50+2t)$ кг/с, S(0)=25, заполнение при t=25 с. Условие экзамена просит модель и время, без решения ODE.

## Motion with Resistance
При линейном сопротивлении и отсутствии других сил $mv'=-kv$ с k>0. Решение $v=v_0e^{-kt/m}$, положение $s=s_0+(mv_0/k)(1-e^{-kt/m})$. Скорость стремится к нулю asymptotically; полное предельное расстояние mv₀/k конечно.

При постоянной силе тяжести и выбранном положительном направлении вниз $mv'=mg-kv$, terminal velocity mg/k. Знаки меняются с выбором оси, поэтому сначала зафиксируй направление.

## Maximum Amount in a Mixing Problem
Максимальную массу вещества ищут по S'=0, затем проверяют тип и физические концы времени. Maximum концентрации S/V — другая задача, требующая derivative отношения. В домашке 16.3 №13 и №15 доступны полные оригинальные условия с единицами из книги.

# 16.4 | Graphical Solutions of Autonomous Equations
Equilibrium · phase line · stable and unstable solutions

## Autonomous Differential Equations
В $y'=F(y)$ правая часть не зависит явно от времени. Equilibrium — постоянные решения $y=y_*$, где F(y*)=0. Разметь эти корни на оси y и установи знак F в каждом промежутке: при F>0 решения растут, при F<0 убывают.

Если выполнены условия единственности, разные решения не пересекаются, а непостоянное решение не проходит через equilibrium за конечное время. При нарушении единственности этот вывод может не действовать.

## Stability of Equilibria
Если стрелки с обеих сторон направлены к y*, equilibrium asymptotically stable; если от него — unstable. Если с одной стороны притягивает, с другой отталкивает, его называют semistable, semistable.

При differentiable F простой тест: F'(y*)<0 даёт asymptotic stability, F'(y*)>0 — unstable. Если derivative равна нулю, нужно исследовать знаки самой F; линейный тест не решает вопрос.

## Worked Example: The Logistic Equation
Для $p'=kp(1-p)$, k>0, equilibrium 0 и 1. На 0<p<1 стрелки направлены вверх, при p>1 вниз, при p<0 также вниз. Ноль unstable, единица asymptotically stable. В физической модели доли ограничиваемся [0,1].

Если 0<p(0)<1, p(t) monotonic стремится к 1; при p(0)=0 остаётся нулём. Поэтому утверждение «в итоге услышат все» нуждается в ненулевой начальной доле. Наибольшая скорость достигается при p=1/2.

## Solution Sketches and Required Analysis
На графике t–y нарисуй горизонтальные equilibrium, непостоянные monotonic curve между ними и asymptotic уровни в соответствии со стрелками. Сдвиг по t сохраняет решение autonomous equation.

Для указанных домашних заданий 16.4 №1,7,10,12,14,18 исследовать знак second derivative решений не требуется. Поэтому обязательный разбор ограничивается equilibrium, stability, знаками y' и долгосрочным поведением. Полный материал книги доступен отдельно.
