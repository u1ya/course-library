# 4.1 | Extreme Values of Functions on Closed Intervals
Extreme Value Theorem · critical points · closed interval method

## Extreme Values and the Extreme Value Theorem
Absolute maximum f на D достигается в c, если $f(c)\ge f(x)$ для всех $x\in D$; minimum определяется обратным неравенством. Local extremum сравнивает значения в некоторой окрестности c, ограниченной domain. По принятой в книге договорённости local extremum рассматриваются во внутренних точках; концы проверяются отдельно для абсолютных.

**Extreme Value Theorem:** continuous на конечном замкнутом отрезке $[a,b]$ function достигает absolute maximum и minimum. Открытый интервал или discontinuity могут нарушить вывод. Например, $f(x)=x$ на (0,1) не достигает ни одной из своих точных верхней и нижней граней.

## Fermat’s Theorem and Critical Points
Если f имеет local extremum во внутренней точке c и differentiable в c, то $f'(c)=0$. Доказательство: при maximum отношения приращений справа неположительны, слева неотрицательны; общий limit может быть только нулём.

Critical point — внутренняя точка области f, где derivative равна нулю или не существует. Кандидат обязан принадлежать области f. Обратное к Fermat’s Theorem неверно: $x^3$ имеет нулевую derivative в нуле без extremum. У $|x|$ minimum существует без derivative.

## Closed Interval Method
Проверь continuity. Найди все critical point внутри отрезка. Вычисли f в каждой из них и на обоих концах. Сравни именно значения function. Назови отдельно координаты достижения и сами экстремальные значения.

Например, для $f=x^3-6x^2+9x+2$ на [0,4]: $f'=3(x-1)(x-3)$; значения в 0,1,3,4 равны 2,6,2,6. Absolute minimum 2 достигается в 0 и 3, maximum 6 — в 1 и 4. Пропуск концов дал бы неполный ответ.

# 4.2 | The Mean Value Theorem
Mean Value Theorem (MVT) · Lagrange’s Mean Value Theorem · Rolle’s Theorem · corollaries · derivative bounds

## Mean Value Theorem: Hypotheses and Statement
Пусть $a<b$. Требуются два отдельных условия: f continuous на всём замкнутом отрезке $[a,b]$ и differentiable в каждой точке открытого интервала $(a,b)$. Тогда существует $c\in(a,b)$, для которого $f'(c)=\frac{f(b)-f(a)}{b-a}$. Derivatives в endpoints не требуются.

Instantaneous rate of change в c равна average rate of change на отрезке. Геометрически tangent line в c параллельна secant line через конечные точки графика. Сокращение MVT обычно относится именно к этой theorem. Также используется название Lagrange’s Mean Value Theorem.

## Rolle’s Theorem: Statement and Proof
Если f continuous на $[a,b]$, differentiable на $(a,b)$ и $f(a)=f(b)$, существует $c\in(a,b)$ с f'(c)=0. По Extreme Value Theorem достигаются maximum и minimum. Если f постоянна, подходит любая interior point. Если не постоянна, хотя бы одно из extreme values достигается внутри, и Fermat’s Theorem даёт нулевую derivative.

## Mean Value Theorem: Full Proof
Обозначь $m=\frac{f(b)-f(a)}{b-a}$ и $h(x)=f(x)-f(a)-m(x-a)$. Вычитаемая linear function — secant line. Поэтому h continuous на [a,b] и differentiable на (a,b), а прямая подстановка даёт h(a)=h(b)=0.

Rolle’s Theorem обеспечивает c внутри интервала с h'(c)=0. Но h'=f'−m, следовательно $f'(c)=m=\frac{f(b)-f(a)}{b-a}$. Все hypotheses Rolle здесь проверены, поэтому доказательство завершено.

## Worked Example and Geometric Meaning
Для f(x)=x² на [1,3] оба hypotheses выполнены, поскольку polynomial continuous и differentiable всюду. Secant slope равен (9−1)/(3−1)=4. Уравнение 2c=4 даёт c=2; проверка 1<2<3 подтверждает, что найденная точка допустима.

Физическая интерпретация: если за 8 секунд пройдено displacement 176 м и position function удовлетворяет hypotheses, то в некоторый момент velocity была 22 м/с. Это утверждение об existence, а не о постоянной velocity.

## Why Every Hypothesis Matters
Для |x| на [−1,1] continuity выполнена, но differentiability в нуле нарушена. Secant slope равен нулю, а derivative равна −1 слева и 1 справа. Поэтому interior point с derivative 0 нет. Это не противоречит MVT.

При отсутствии continuity в endpoint theorem тоже может не работать: f(x)=x для 0≤x<1 и f(1)=0 даёт одинаковые endpoint values, но derivative 1 на всём (0,1). Нельзя применять Rolle к этому примеру.

## Corollaries and Derivative Bounds
Если f'=0 во всех точках интервала I, MVT для любых двух его точек даёт равенство значений f: функция constant на I. Если f'=g' на I, к разности применяется тот же результат: f−g=C. Один интервал существенен; на разных компонентах domain constants могут различаться.

Если $m\le f'(x)\le M$ внутри [a,b], то $m(b-a)\le f(b)-f(a)\le M(b-a)$. При $|f'|\le K$ получаем $|f(b)-f(a)|\le K|b-a|$. Например, $|\sin b-\sin a|\le|b-a|$, поскольку |cos x|≤1.

## Zeros, Uniqueness, and Assigned Exercises
Между двумя различными zeros differentiable function при соответствующей continuity есть zero derivative по Rolle. Для uniqueness root объедини existence по Intermediate Value Theorem с отсутствием zeros derivative.

Пункт 15a(iii): y=(x+1)(x−2)² имеет zeros −1 и 2. Derivative 3x(x−2) имеет zeros 0 и 2; внутренний zero между −1 и 2 — это 0. Запись «15 a, (iii), 15b» трактуется как 15a(iii) и 15b.

## Related Mean Value Theorems
Mean Value Theorem for Definite Integrals находится в 5.4: continuous f принимает своё average value. Cauchy’s Mean Value Theorem находится в 7.5: отношение increments двух функций связывается с отношением их derivatives. Это отдельные statements; все три доступны через Theorems & Rules.

# 4.3 | Monotonic Functions and the First Derivative Test
Increasing and decreasing functions · first derivative test

## Monotonicity and the Sign of the Derivative
Если f continuous на интервале и differentiable внутри, $f'>0$ внутри влечёт строгое возрастание, $f'<0$ — строгое убывание, $f'=0$ — постоянство. Доказательство: применить Mean Value Theorem к любым $x_1<x_2$ и посмотреть знак $f(x_2)-f(x_1)=f'(c)(x_2-x_1)$.

Условия $f'\ge0$ и $f'\le0$ гарантируют неубывание и невозрастание. Строго возрастающая differentiable function может иметь нулевую derivative в отдельных точках: $x^3$.

## Sign Chart
Разбей domain по critical point и точкам discontinuity. На каждом интервале установи знак derivative. Проверка одного числа достаточна, когда уже известно, что знак на этом интервале не меняется, например для continuous derivative без нулей и discontinuity.

Обязательно отмечай интервалы, исключённые из области. Формула $f'=-1/x^2<0$ означает убывание $1/x$ отдельно на отрицательной и положительной полуосях; нельзя объединять их в один интервал.

## First Derivative Test
При continuity f в critical point c смена знака f' с плюса на минус даёт local maximum, с минуса на плюс — minimum. Если знак одинаков с двух сторон, local extremum нет. Само значение $f'(c)$ может не существовать.

Для $f=x^3-3x$ derivative $3(x-1)(x+1)$ положительна вне [−1,1] и отрицательна внутри. Maximum в −1 со значением 2, minimum в 1 со значением −2. Подстановка только $f'=0$ нашла бы кандидатов, но не их тип.

# 4.4 | Concavity and Curve Sketching
Concavity · inflection points · second derivative test · curve sketching

## Concavity and the Second Derivative
График concave up на интервале, когда f' возрастает, и concave down, когда f' убывает. Если существует $f''>0$, имеем concave up; если $f''<0$ — concave down. Геометрически для differentiable concave up function tangent line лежат ниже графика на таком интервале.

Inflection point — точка continuous графика, при прохождении которой меняется направление concavity. Значение $f''=0$ или отсутствие second derivative даёт только кандидата. Для $x^4$ нуль second derivative в нуле не является перегибом; для $x^3$ является.

## Second Derivative Test
Если $f'(c)=0$, f' определена в окрестности c, $f''$ continuous около c, то $f''(c)>0$ даёт local minimum, а $f''(c)<0$ — maximum. В более общей формулировке достаточно существования соответствующей second derivative в c и условий применимости теста. При $f''(c)=0$ тест ничего не решает.

Это видно по $x^4$, $-x^4$, $x^3$: во всех трёх случаях первые две derivative в нуле равны нулю, но получаются minimum, maximum и отсутствие extremum.

## Curve-Sketching Strategy
Найди область, симметрии, пересечения осей, discontinuity и asymptote. Затем вычисли f', составь таблицу monotonicity и extremum. Вычисли f'', установи интервалы concavity и реальные перегибы. Нанеси характерные точки и согласуй все ограничения на одном эскизе.

Для $f=x^3-6x^2+9x+2$ имеем $f''=6(x-2)$, поэтому перегиб (2,4), concave down при $x<2$, concave up при $x>2$. Для rational function discontinuity не является inflection point, даже если знак second derivative меняется через него.

# 4.5 | Applied Optimization
Objective function · constraints · global optimization

## Objective Function and Constraints
Назови искомую величину — площадь, стоимость, время, расстояние — и запиши objective function. Отдельно запиши ограничения. Исключи лишние переменные и укажи физически допустимую область оставшейся переменной.

Минимизация квадрата неотрицательного расстояния эквивалентна минимизации самого расстояния. Но заменить произвольную function её квадратом без контроля знака нельзя.

## Finding and Justifying the Optimum
Найди critical point внутри допустимого интервала. На замкнутом ограниченном интервале сравни значения на концах и во всех critical point. На открытом или неограниченном интервале исследуй также поведение у границ и на бесконечности. Докажи, что полученный extremum глобальный, например сменой знака derivative на всей области.

Second derivative в одной точке доказывает локальный тип, но сама по себе не сравнивает эту точку со всеми возможными конкурентами.

## Worked Example: A Rectangle
При фиксированном периметре P стороны x и $P/2-x$. Площадь $A=x(P/2-x)$ при $0\le x\le P/2$. Derivative $A'=P/2-2x$ обращается в ноль при $x=P/4$, second derivative −2. На концах площадь 0, внутри найден maximum $P^2/16$: оптимален квадрат.

## Common Modeling Errors
Различай площадь поверхности с крышкой и без крышки; радиус и диаметр; линейную и квадратную стоимость материала. Если условие требует только поставить задачу или выбрать один подпункт, учитывай именно указанную часть. В ответе восстанови все размеры и единицы, а не только значение вспомогательной x.

# 4.6 | Newton’s Method
Newton iteration · convergence · failure modes

## Newton’s Method: Formula and Geometry
Для решения $f(x)=0$ tangent line в $x_n$ пересекает ось x в $x_{n+1}=x_n-f(x_n)/f'(x_n)$, если $f'(x_n)\ne0$. Повторяй с новым приближением. Начальная точка важна: метод локальный и не обещает нужный корень из любого старта.

Для $f=x^2-2$: $x_{n+1}=(x_n+2/x_n)/2$. При $x_0=1$ получаем $x_1=3/2$, затем $x_2=17/12$.

## Convergence and Stopping Criteria
Около простого корня r при достаточно гладкой f, $f'(r)\ne0$ и близком старте ошибка обычно квадратична: $e_{n+1}\approx[f''(r)/(2f'(r))]e_n^2$. При кратных корнях обычный метод часто converges лишь линейно.

Критерий маленького шага полезен, но не заменяет проверку невязки $|f(x_n)|$ и domain. Если нужна гарантированная точность, используй доказанную оценку ошибки или изолирующий интервал с подходящим методом.

## Failure Modes
Нулевая или малая derivative приводит к неопределённому или очень большому шагу. Возможны циклы, уход из domain и convergence к другому корню. Для $f=x^3-2x+2$ старт 0 даёт цикл 0 → 1 → 0. График помогает выбрать старт, но не является универсальным доказательством convergence.

# 4.7 | Antiderivatives
Antiderivative · indefinite integral · initial value problem

## Families of Antiderivatives
F — antiderivative f на интервале I, если $F'=f$ на I. Если F и G — две antiderivative на одном интервале, то $F-G=C$ по Mean Value Theorem. Поэтому $\int f(x)\,dx=F(x)+C$ — семейство function.

На несвязной области постоянные могут отличаться по компонентам. Например, для $1/x$ общий вид $\ln|x|+C$ имеет независимые постоянные на отрицательной и положительной полуосях.

## Basic Antiderivative Formulas
- $\int x^n dx=x^{n+1}/(n+1)+C$ при $n\ne-1$ на допустимом интервале.
- $\int \cos x\,dx=\sin x+C$, $\int\sin x\,dx=-\cos x+C$.
- $\int\sec^2x\,dx=\tan x+C$, $\int\csc^2x\,dx=-\cot x+C$.
- $\int\sec x\tan x\,dx=\sec x+C$, $\int\csc x\cot x\,dx=-\csc x+C$.

Линейность integration позволяет складывать antiderivative и выносить постоянный множитель. Проверка ответа — differentiation, которое должно вернуть исходный integrand.

## Initial Conditions and Motion
Если дано $y'=f(x)$ и $y(a)=b$, сначала найди $y=F(x)+C$, затем $C=b-F(a)$. Для движения с acceleration $a(t)$ интегрируй дважды; начальные скорость и положение определяют две разные постоянные.

Пример: $s''=-g$, $s'(0)=v_0$, $s(0)=s_0$ дают $s'=v_0-gt$, $s=s_0+v_0t-gt^2/2$. Каждый integral добавляет собственную постоянную.

# 5.1 | Area and Estimating with Finite Sums
Finite sums · lower and upper sums · accumulated change

## Rectangle Approximations
Для неотрицательной f на [a,b] разбей отрезок на n частей ширины $\Delta x=(b-a)/n$. Приближай площадь суммой $\sum f(c_i)\Delta x$, где $c_i$ выбран внутри i-го промежутка. Левые концы, правые концы и середины дают разные конечные суммы.

Для возрастающей function left endpoint sum не превышает площадь, правая не меньше. Для убывающей направление меняется. Для немонотонной function название «левая» само по себе не указывает, верхняя это оценка или нижняя.

## Lower Sums and Upper Sums
На каждом подотрезке возьми наименьшую высоту $m_i$ и наибольшую $M_i$. Тогда $L=\sum m_i\Delta x_i$, $U=\sum M_i\Delta x_i$. Любая сумма с промежуточными высотами лежит между ними. При всё более мелком partition continuous function разность U−L стремится к нулю.

## Area and Motion
Если v(t) положительна, сумма $\sum v(c_i)\Delta t_i$ приближает distance traveled. При скорости со знаком она приближает смещение. Для расстояния используй $|v|$. Единицы проверяются произведением: скорость на время даёт длину.

Пример: для $f=x^2$ на [0,1] при n=2 left endpoint sum 1/8, правая 5/8, сумма по серединам 5/16; точная площадь позднее получается 1/3. Увеличение n уменьшает ширину прямоугольников и ведёт к limit.

# 5.2 | Sigma Notation and Limits of Finite Sums
Sigma notation · summation formulas · partition norm

## Summation Rules
$\sum_{k=1}^n a_k$ означает $a_1+\cdots+a_n$. Индекс — фиктивная переменная; его можно переименовать, но границы и выражение должны оставаться согласованными. Постоянный множитель выносится, суммы и разности распределяются по членам.

- $\sum_{k=1}^n1=n$, $\sum_{k=1}^nk=n(n+1)/2$.
- $\sum_{k=1}^nk^2=n(n+1)(2n+1)/6$.
- $\sum_{k=1}^nk^3=[n(n+1)/2]^2$.

При telescoping sum выпиши несколько первых и последних слагаемых, чтобы увидеть сокращение и не потерять границы.

## Partitions and Partition Norm
Partition P: $a=x_0<x_1<\cdots<x_n=b$, ширины $\Delta x_i=x_i-x_{i-1}$. Норма $\|P\|=\max_i\Delta x_i$. Riemann sum $\sum_{i=1}^n f(c_i)\Delta x_i$ выбирает $c_i\in[x_{i-1},x_i]$.

Условие $n\to\infty$ само по себе не гарантирует измельчения всех частей для неравномерных partition. Нужен переход $\|P\|\to0$. Для равномерного partition достаточно n→∞.

## Worked Example: A Limit of Sums
Для $f=x^2$ на [0,1] правые концы $k/n$ дают $R_n=\frac1{n^3}\sum k^2=\frac{(n+1)(2n+1)}{6n^2}\to1/3$. На [a,b] правый конец равен $a+k(b-a)/n$, и внешний множитель ширины $(b-a)/n$ обязателен.

# 5.3 | The Definite Integral
Riemann integral · signed area · integral mean value theorem

## Definition and Integrability
Число $\int_a^b f(x)dx$ — общий limit всех Riemann sum при partition norm, стремящейся к нулю, независимо от допустимых выборов точек. Ограниченная continuous на [a,b] function integrable. Ограниченные piecewise continuous function с конечным числом discontinuity также integrable.

В обычном integral Римана function на конечном отрезке должна быть ограничена. Неограниченный integrand требует improper integral из 8.8.

## Signed Area and Integral Properties
Integral — площадь над осью минус площадь под осью. Полная geometric area равна $\int_a^b|f(x)|dx$. По определению $\int_a^a f=0$, $\int_b^a f=-\int_a^b f$.

Линейность: $\int(\alpha f+\beta g)=\alpha\int f+\beta\int g$. Аддитивность: $\int_a^b f+\int_b^c f=\int_a^c f$. При $a<b$ и $f\le g$ имеем $\int_a^b f\le\int_a^b g$; если $m\le f\le M$, то $m(b-a)\le\int_a^bf\le M(b-a)$.

Следует $|\int_a^b f|\le\int_a^b|f|$. Из $\int f=0$ не следует $f=0$: положительные и отрицательные площади могут компенсироваться.

## Average Value and the Mean Value Theorem for Integrals
Average value of a function на [a,b]: $f_{avg}=\frac1{b-a}\int_a^b f$. Для continuous f существует c на отрезке с $f(c)=f_{avg}$, то есть $\int_a^b f=f(c)(b-a)$. Доказательство: оценить integral minimum и maximum, затем применить Intermediate Value Theorem.

Для $x^2$ на [0,1] среднее 1/3, и подходящее c равно $1/\sqrt3$. Это среднее по всему промежутку, а не обязательно среднее конечных значений.

# 5.4 | The Fundamental Theorem of Calculus
Fundamental Theorem of Calculus · accumulation function · net change

## Fundamental Theorem of Calculus, Part 1
Если f continuous на [a,b], function $F(x)=\int_a^x f(t)dt$ continuous на [a,b] и differentiable внутри, причём $F'(x)=f(x)$. Короткое доказательство: отношение приращений F есть среднее f на маленьком промежутке; по continuity оно стремится к f(x).

С переменными limit и differentiable u,v: $\frac d{dx}\int_{u(x)}^{v(x)}f(t)dt=f(v(x))v'(x)-f(u(x))u'(x)$. Здесь f — function только t; при дополнительной зависимости от x нужна другая формула.

## Fundamental Theorem of Calculus, Part 2
Если f continuous на [a,b], а G — её antiderivative, то $\int_a^b f(x)dx=G(b)-G(a)$. Доказательство: antiderivative накопления и G имеют одну derivative, значит отличаются константой; разность на концах совпадает.

Обозначение $[G(x)]_a^b$ означает именно $G(b)-G(a)$. Constant of integration сокращается в definite integral, но необходима в неопределённом.

## Net Change Theorem
$\int_a^b F'(x)dx=F(b)-F(a)$. Для движения это смещение; total distance traveled $\int_a^b|v(t)|dt$. Для потока это итоговое изменение количества, при учёте правильного знака входа и выхода.

## Worked Example: Variable Limits of Integration
Если $H(x)=\int_{x^2}^{\cos x}\sin(t^3)dt$, то $H'(x)=-\sin(\cos^3x)\sin x-2x\sin(x^6)$. Не нужно искать antiderivative $\sin(t^3)$: Fundamental Theorem of Calculus даёт derivative напрямую.

Continuous f обязательно имеет antiderivative, заданную накопленным integral, даже когда её нельзя выразить элементарными function.

# 5.5 | Indefinite Integrals and the Substitution Method
Substitution rule · reverse chain rule · constants of integration

## Substitution as the Reverse Chain Rule
Если $F'=f$, то $\int f(g(x))g'(x)dx=F(g(x))+C$. Обозначь $u=g(x)$, $du=g'(x)dx$, переведи весь integral к u, проинтегрируй и вернись к x.

Подстановка удобна, когда виден внутренний аргумент и его derivative с постоянным множителем. Например, $\int2x\cos(x^2)dx=\sin(x^2)+C$. Если вместо 2x стоит x, возникает множитель 1/2.

## Basic Formulas and Domain Restrictions
$\int u^n du=u^{n+1}/(n+1)+C$ при $n\ne-1$; исключительный случай $\int du/u=\ln|u|+C$ изучается в 7.2. Для trigonometric function используй таблицу antiderivative с правильными знаками.

Нельзя писать $du=g'(x)$ без dx при формальной замене differential. После подстановки внутри integral не должны одновременно оставаться несвязанные x и u.

## Worked Example and Verification
$\int x\sqrt{1+x^2}dx$: положи $u=1+x^2$, $du=2x dx$. Получаем $\frac12\int u^{1/2}du=\frac13(1+x^2)^{3/2}+C$. Differentiation ответа возвращает $x\sqrt{1+x^2}$.

При записи семейства antiderivative одна произвольная постоянная поглощает суммы и постоянные множители других произвольных констант. Область исходного выражения и допустимость преобразований сохраняются.

# 5.6 | Definite Integral Substitutions and the Area Between Curves
Change of limits · symmetry · area between curves

## Substitution and Changing the Limits
При подходящей continuous f и differentiable g правило имеет вид $\int_a^b f(g(x))g'(x)dx=\int_{g(a)}^{g(b)}f(u)du$. Переводи обе границы к u. Если integral уже полностью записан по u, старые x-границы использовать нельзя.

Не обязательно требовать возрастания g: ориентированные limit сами учитывают знак. Можно также найти antiderivative в x и подставить исходные границы, но нельзя смешивать эти два подхода.

## Symmetry
Для integrable нечётной f на [−a,a] integral равен 0. Для чётной он равен $2\int_0^a f$. Доказательство получается заменой $u=-x$ в левой половине. Перед использованием обязательно проверь симметрию области и function.

## Area Between Curves
Если $f\ge g$ на [a,b], площадь $A=\int_a^b(f-g)dx$. При смене порядка разбей интервал по точкам пересечения; эквивалентно $A=\int_a^b|f-g|dx$. Для горизонтальных полос интегрируй «правая x-граница минус левая» по y.

Пример: между $y=x$ и $y=x^2$ от 0 до 1 площадь $\int_0^1(x-x^2)dx=1/6$. Сначала реши уравнение пересечения, затем установи верхнюю curve тестовой точкой.

Integral модуля может требовать partition по нулям. На графике не теряй отдельные ограниченные области и различай сумму их площадей со знаком и без знака.

# 6.1 | Volumes Using Cross-Sections
Slicing · disks · washers

## Volume by Cross-Sections
Если площадь перпендикулярного оси сечения равна A(x) и корректно integrable, объём $V=\int_a^b A(x)dx$. Тонкий слой имеет объём приблизительно $A(x)\Delta x$, а limit суммы даёт integral. Единицы: площадь на длину даёт кубические единицы.

Если основание сечения имеет длину s, площадь квадрата $s^2$, равностороннего треугольника $\sqrt3s^2/4$, полукруга с диаметром s — $\pi s^2/8$. Важно, является заданный отрезок радиусом или диаметром.

## Disk Method and Washer Method
При вращении области вокруг оси, перпендикулярной сечениям, диск даёт $A=\pi R^2$, шайба $A=\pi(R^2-r^2)$. Радиусы — расстояния от оси вращения до соответствующих границ, поэтому они неотрицательны.

Вокруг $y=c$ вертикальная полоса использует расстояния $|f(x)-c|$ и $|g(x)-c|$, но внешнюю границу определяют геометрически. Если ось проходит через область, внутренний радиус может стать нулём и потребуется partition.

## Choosing the Variable of Integration
Вокруг вертикальной оси удобны горизонтальные шайбы и integration по y. Для области $0\le x\le\sqrt y$, $0\le y\le1$, вращаемой вокруг y-оси, $R=\sqrt y$, $r=0$, поэтому $V=\pi\int_0^1y\,dy=\pi/2$.

В этой программе метод цилиндрических оболочек из 6.2 пропущен: задания 6.1 можно оформлять методом сечений. Выбор dx или dy должен соответствовать направлению полосы и формуле A.

# 6.3 | Arc Length
Arc length · rectifiable curve · arc-length differential

## Arc Length of a Function Graph
Для $y=f(x)$ с continuous derivative на [a,b] длина $L=\int_a^b\sqrt{1+[f'(x)]^2}dx$. Формула получается из суммы длин хорд по теореме Пифагора и Mean Value Theorem. Достаточность continuity f' удобна; более общие curve требуют дополнительных условий.

Если легче выразить x через y, то $L=\int_c^d\sqrt{1+[g'(y)]^2}dy$ для $x=g(y)$. Обе формулы измеряют одну геометрическую длину при корректном описании дуги.

## Arc-Length Differential
$ds=\sqrt{dx^2+dy^2}$. При движении с возрастающим x: $ds=\sqrt{1+(y')^2}dx$; как неотрицательный элемент длины в общем случае используют $|dx|$. Длина положительна и не зависит от направления обхода, поэтому limit выбирают в возрастающем порядке.

## Simplifying the Integrand
Сначала вычисли derivative, затем весь квадрат и выражение $1+(f')^2$. В учебных задачах оно часто становится полным квадратом. Обязательно $\sqrt{q^2}=|q|$; знак q устанавливают на интервале.

Для прямой $y=mx+b$ длина между x=a и x=b равна $(b-a)\sqrt{1+m^2}$, что совпадает с расстоянием между концами. Если элементарной antiderivative нет, корректно поставленный integral всё равно точно задаёт длину.

# 6.4 | Areas of Surfaces of Revolution
Surface of revolution · radius · arc length

## Surface Area Formula
Площадь боковой surface of revolution $S=\int 2\pi r\,ds$, где r — расстояние дуги до оси, а ds — элемент длины. Для вращения $y=f(x)\ge0$ вокруг x-оси: $S=2\pi\int_a^b f(x)\sqrt{1+[f'(x)]^2}dx$.

Для вращения вокруг y-оси при $x\ge0$: $S=2\pi\int_a^b x\sqrt{1+[f'(x)]^2}dx$. Если curve задана x=g(y), используй $ds=\sqrt{1+[g'(y)]^2}dy$.

## Radius of Revolution
Вокруг $y=c$ радиус $|y-c|$, вокруг $x=c$ — $|x-c|$. Расстояние, а не сама координата, определяет длину окружности. Если curve пересекает ось, проверь partition и отсутствие многократного учёта одной поверхности.

## Why the Formula Uses ds
Тонкая часть curve при вращении даёт усечённый конус, площадь которого приближается произведением средней окружности на slope длину. Поэтому множитель длины — ds, а не просто dx. Формула $2\pi\int r\,dx$ без корня обычно неверна.

Пример: отрезок $y=R$, $0\le x\le h$, вращается вокруг x-оси. Получается цилиндр с боковой площадью $2\pi Rh$. Торцевые диски в integral боковой поверхности не входят; добавляй их отдельно только по условию.

# 6.5 | Work and Fluid Forces
Work · Hooke’s law · pumping liquids · fluid pressure

## Work Done by a Variable Force
Для силы, направленной вдоль движения, $W=\int_a^b F(x)dx$. Постоянная сила даёт $F(b-a)$. Работа может быть отрицательной, если сила противодействует перемещению. Единица в SI — джоуль, то есть Н·м.

Hooke’s Law: удерживающая сила для растяжения пружины на x равна kx; возвращающая сила самой пружины −kx. Работа по растяжению от a до b равна $k(b^2-a^2)/2$. Жёсткость находят из данных силы и удлинения в согласованных единицах.

## Pumping Liquids
Для горизонтального слоя объёма $A(y)dy$ и weight density $\gamma=\rho g$ вес равен $\gamma A(y)dy$. Если слой поднимают на расстояние D(y), работа $W=\int\gamma A(y)D(y)dy$. Учитывай уровень выхода трубы, а не только верх резервуара.

Mass density $\rho$ измеряется в кг/м³, weight density $\gamma$ — Н/м³. Если дано 9800 Н/м³, повторно умножать на g нельзя.

## Hydrostatic Pressure and Fluid Force
На глубине h ниже свободной поверхности давление $p=\gamma h$. Для вертикальной пластины горизонтальная полоса ширины w(y) имеет площадь $w(y)dy$, поэтому сила на одну сторону $F=\int\gamma h(y)w(y)dy$. Глубина и координата y могут быть разными величинами.

Для полукруга радиуса 5 над дном, уровень воды y=6: $0\le y\le5$, ширина $2\sqrt{25-y^2}$, глубина $6-y$. Получаем $F=9800\int_0^5(6-y)2\sqrt{25-y^2}dy$. Это требуемая постановка в Final 2025 №10; вычислять integral в том задании не требуется.
