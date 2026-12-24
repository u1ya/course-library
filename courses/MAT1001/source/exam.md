# 1.i | 4.1 | 3 | 0 | tf | false
If f is continuous on (a,b), must it attain an absolute maximum and an absolute minimum in (a,b)?
## Ответ
False.
## Разбор
Extreme Value Theorem требует continuity на **замкнутом ограниченном** отрезке. Контрпример $f(x)=x$ на (0,1): function continuous, но не достигает ни 0, ни 1. Нельзя переносить вывод теоремы с [a,b] на (a,b).

# 1.ii | 7.1 | 3 | 0 | tf | true
If f is increasing and positive on I, is $g(x)=1/f(x)$ decreasing on I?
## Ответ
True.
## Разбор
Для $x_1<x_2$ имеем $0<f(x_1)<f(x_2)$ при строгом возрастании. После перехода к обратным величинам $1/f(x_1)>1/f(x_2)$. При нестрогой трактовке monotonicity получается соответствующее нестрогое убывание. Derivative и differentiability здесь не нужны.

# 1.iii | 4.4 | 3 | 0 | tf | false
If $f'(c)=0$ and $f''(c)=0$, is an extremum at c impossible?
## Ответ
False.
## Разбор
При нулевой second derivative Second Derivative Test не даёт заключения. У $f(x)=x^4$ в нуле обе derivative равны нулю, но есть строгий minimum. У $-x^4$ maximum, у $x^3$ extremum нет.

# 1.iv | 7.5 | 3 | 0 | choice | b
Find $\lim_{x\to-\infty}(1+1/x)^x$. Options: (a) $1/e$; (b) e; (c) 0; (d) $-\infty$.
## Ответ
(b), e.
## Разбор
Основание положительно для x<−1. Logarithm выражения $x\ln(1+1/x)=\ln(1+u)/u\to1$ при u=1/x→0 слева. Следовательно исходный limit равен e.

# 1.v | 4.2 | 3 | 1 | tf | true
If f is differentiable on [a,b] and $f(b)>f(a)$, must $f'(x)>0$ at some point between a and b?
## Ответ
True.
## Разбор
Differentiability на отрезке в стандартной экзаменационной трактовке включает continuity на концах и differentiability внутри. По Mean Value Theorem существует $c\in(a,b)$ с $f'(c)=(f(b)-f(a))/(b-a)>0$. Это не утверждает положительности derivative во всех точках.

# 1.vi | 7.8 | 3 | 1 | tf | true
If $f(x)=o(g(x))$ as x→929, does $f(x)=O(g(x))$ as x→929?
## Ответ
True.
## Разбор
По определению little-o отношение f/g стремится к нулю там, где оно определено. В достаточно малой проколотой окрестности $|f/g|\le1$, значит $|f|\le|g|$, что даёт big-O с C=1. То же следует из определения little-o через неравенства, включая нули g. Число 929 — обычная конечная предельная точка.

# 1.vii | 7.8 | 3 | 1 | tf | false
Is $1/x-1/x^2=o(1/x)$ as x→∞?
## Ответ
False.
## Разбор
Отношение к 1/x равно $1-1/x\to1$, а для little-o требовался ноль. Верно лишь $1/x-1/x^2=O(1/x)$ и эквивалентность 1/x на бесконечности.

# 1.viii | 7.8 | 3 | 1 | number | 2
f is continuous in an open interval containing 0, and $f(x)=1+2x+O(x^2)$ as x→0. Find f'(0).
## Ответ
2.
## Разбор
По continuity f(0)=1. Поэтому $[f(x)-f(0)]/x=2+O(x)\to2$. Деление остатка O(x²) на x допустимо в проколотой окрестности и даёт O(x).

# 1.ix | 4.6 | 3 | 1 | number | 1.5
Use Newton’s method for $x^2-2=0$ with x₀=1. Compute x₁.
## Ответ
$x_1=3/2$.
## Разбор
$x_1=x_0-f(x_0)/f'(x_0)=1-(1-2)/2=3/2$. Это первое приближение после заданного x₀, а не второе или сам корень.

# 1.x | 5.3 | 3 | 1 | tf | false
If $\int_0^1 f(x)dx=4$ and f≥0, must $\int_0^1\sqrt{f(x)}dx=2$?
## Ответ
False.
## Разбор
Возьми $f(x)=12x^2$ на [0,1]. Тогда integral f равен 4, но integral корня равен $\sqrt{12}/2=\sqrt3\ne2$. Нелинейную операцию извлечения корня нельзя выносить через integral.

# 1.xi | 4.5 | 3 | 1 | manual | 
Find a<b maximizing $\int_a^b(x-x^2)dx$.
## Ответ
$a=0$, $b=1$; максимальное значение $1/6$.
## Разбор
Integrand положителен только между 0 и 1 и отрицателен снаружи. Любой отрезок может собрать не больше всей положительной площади; включение внешней части только уменьшает integral. Поэтому оптимальны a=0,b=1, а integral равен $[x^2/2-x^3/3]_0^1=1/6$.

# 1.xii | 5.4 | 3 | 1 | tf | true
If f is continuous on [a,b], is f the derivative of some function there?
## Ответ
True, с обычной односторонней трактовкой derivative на концах.
## Разбор
Положи $F(x)=\int_a^x f(t)dt$. По Fundamental Theorem of Calculus F'=f внутри отрезка; на концах получаются соответствующие one-sided derivative. При необходимости f можно continuous продолжить за концы постоянными значениями и получить двусторонние derivative antiderivative на большем интервале.

# 1.xiii | 7.1 | 3 | 1 | tf | false
Does $y=\sin(2x+\pi/4)$ on $[3\pi/16,11\pi/16]$ have an inverse?
## Ответ
False.
## Разбор
Аргумент sine проходит от $5\pi/8$ до $13\pi/8$, включая minimum при $3\pi/2$. Function сначала убывает, затем возрастает, и horizontal line test не проходит. Например, x=9π/16 и x=11π/16 дают одинаковый sine, поскольку аргументы 11π/8 и 13π/8 симметричны относительно 3π/2.

# 1.xiv | 7.6 | 3 | 1 | manual | 
For x>1, evaluate $\arcsin\frac{2x}{x^2+1}+\arctan\frac{x^2-1}{2x}$.
## Ответ
$\pi/2$.
## Разбор
Пусть $\alpha=\arcsin(2x/(x^2+1))$. При x>1 угол острый; из треугольника $\cos\alpha=(x^2-1)/(x^2+1)$, следовательно $\cot\alpha=(x^2-1)/(2x)>0$. Principal branch arctangent даёт второй угол $\pi/2-\alpha$. Сумма равна π/2. Условие x>1 определяет знак катета и правильную ветвь.

# 1.xv | 7.1 | 3 | 1 | number | 0.5
For $f(x)=e^x+x^3+x$, find $(f^{-1})'(1)$, where f(0)=1.
## Ответ
$1/2$.
## Разбор
$f'(x)=e^x+3x^2+1>0$, поэтому f строго возрастает и invertible на образе. $(f^{-1})'(f(0))=1/f'(0)=1/(1+0+1)=1/2$.

# 1.xvi | 8.7 | 3 | 1 | choice | d
For smooth f, use n equal subintervals, n large and even. Which statement is NOT correct? (a) Trapezoidal is better than left sum. (b) Simpson is better than midpoint. (c) For concave up f, midpoint underestimates. (d) Trapezoidal is better than midpoint.
## Ответ
Ожидаемый вариант: (d).
## Разбор
Стандартный смысл «better» здесь — порядок погрешности и типичные оценки при одинаковом n: left endpoint sum O(1/n), трапеции и середины O(1/n²), Simpson’s Rule O(1/n⁴). При $|f''|\le K$ верхняя оценка ошибки середин вдвое меньше оценки трапеций. Для concave up середины дают занижение. Поэтому общего превосходства трапеций над серединами нет. Буквальное строгое сравнение фактических ошибок в (a),(b) для каждой гладкой f тоже не гарантируется, например из-за точности на polynomial; экзаменационная формулировка использует обычное сравнение методов.

# 1.xvii | 8.8 | 3 | 2 | tf | false
Let f,g be continuous on [a,∞), 0≤f≤g. Is convergence of $\int_a^\infty f$ equivalent to convergence of $\int_a^\infty g$?
## Ответ
False.
## Разбор
Верно только: convergence integral большей g влечёт convergence меньшей f. Контрпример на [1,∞): $f=1/x^2$, $g=1/x$. Первый integral converges, второй diverges.

# 1.xviii | 16.1 | 3 | 2 | choice | c
Match $dx/dt=x^2-t$ to one of slope fields (a)–(d) on original page 3. Open the original figure before selecting.
## Ответ
(c).
## Разбор
По горизонтальной оси — t, по вертикальной — x. Slope одинаков для x и −x, нули лежат на параболе t=x². При t<0 slope всюду положителен; при t>0 он отрицателен между x=−√t и x=√t и положителен снаружи. Этим признакам соответствует нижний левый рисунок (c). Верхний правый рисунок имеет противоположные знаки.

# 2 | 2.5,7.5,8.2,8.8 | 10 | 3 | manual | 
Let n be a positive integer. Define $f(x)=x^n\ln x$ for 0<x≤1 and f(0)=0. (i) Prove right continuity at 0. (ii) Compute $\int_0^1f(x)dx$.
## Ответ
Right continuity; integral $-1/(n+1)^2$.
## Разбор
(i) $x^n\ln x=\ln x/x^{-n}$ имеет вид (−∞)/(+∞). По L’Hôpital’s Rule отношение derivative $-x^n/n\to0$ при x→0 справа. Поэтому limit совпадает с f(0)=0.

(ii) На [ε,1] интегрируй по частям: u=ln x, dv=xⁿdx. Antiderivative $\frac{x^{n+1}\ln x}{n+1}-\frac{x^{n+1}}{(n+1)^2}$. Limit граничного члена при ε→0 равен нулю по тому же аргументу, поэтому результат −1/(n+1)². С определённым значением f(0) function фактически continuous на [0,1], так что integral является обычным; предельное вычисление корректно обходит формулу с ln0.

# 3 | 2.2,2.4,7.5 | 18 | 3 | manual | 
Find the limits or explain nonexistence: (i) $\lim_{x\to2025^+}\sqrt{x-2025}\sin\frac1{x-2025}$. (ii) $\lim_{x\to0}\frac{2x-\sin2x}{\tan3x-3x}$. (iii) $\lim_{x\to0}(\frac1x-\frac1{\ln(1+x)})$.
## Ответ
(i) 0; (ii) 4/27; (iii) −1/2.
## Разбор
(i) Модуль выражения не превосходит √(x−2025), стремящегося к нулю. Применяется зажатие справа.

(ii) Первые две пары derivative ещё дают 0/0. У третьих derivative limit числителя равен 8, знаменателя 54: для tan3x третий derivative член в нуле равен 54. Поэтому ответ 8/54=4/27. Независимая проверка по локальным членам: $2x-\sin2x=4x^3/3+O(x^5)$, $\tan3x-3x=9x^3+O(x^5)$.

(iii) Приведи к общему знаменателю: $[\ln(1+x)-x]/[x\ln(1+x)]$. Это 0/0. После одного L’Hôpital’s Rule получаем $[-x/(1+x)]/[\ln(1+x)+x/(1+x)]$, снова 0/0. После second derivative числителя −1/(1+x)², знаменателя 1/(1+x)+1/(1+x)²; limit −1/2.

# 4 | 3.6,3.7,5.4,6.3,7.2,7.3 | 18 | 3 | manual | 
Compute: (i) $\frac d{dx}(e^x-1)^x$. (ii) f'(x) for $f(x)=\int_{x^2}^{\cos x}\sin(t^3)dt$. (iii) For $x^2+y^2-e^x=0$, show $ds=\sqrt{\frac{e^{2x}+4(1-x)e^x}{4(e^x-x^2)}}\,dx$ as written in the paper.
## Ответ
(i) $(e^x-1)^x[\ln(e^x-1)+xe^x/(e^x-1)]$, x>0. (ii) $-\sin(\cos^3x)\sin x-2x\sin(x^6)$. (iii) Формула получается implicit differentiation и ds.
## Разбор
(i) При x>0 положи y=(eˣ−1)ˣ. Тогда $\ln y=x\ln(e^x-1)$ и $y'/y=\ln(e^x-1)+xe^x/(e^x-1)$. Умножь на исходное y.

(ii) Применяй Fundamental Theorem of Calculus с цепочкой на обоих limit: значение integrand в верхнем limit умножается на −sin x, затем вычитается значение в нижнем limit, умноженное на 2x.

(iii) $2x+2yy'-e^x=0$, поэтому $y'=(e^x-2x)/(2y)$ на ветви с y≠0. Тогда $1+(y')^2=[4y^2+(e^x-2x)^2]/(4y^2)$. Подставь y²=eˣ−x²: числитель становится e²ˣ+4(1−x)eˣ. Получаем указанный корень при eˣ−x²>0. Неотрицательный элемент длины содержит |dx|; запись экзамена соответствует возрастанию x. В точках y=0 эта форма через y' требует отдельного рассмотрения.

# 5 | 4.1,4.3,4.4 | 16 | 3 | manual | 
For $f(x)=x^3-6x^2+9x+2$ on [0,4]: (i) find interior critical points; (ii) classify them; (iii) find absolute maximum/minimum; (iv) determine concavity and inflection points.
## Ответ
Критические x=1,3. Local maximum (1,6), minimum (3,2). Absolute maximum 6 при x=1,4; absolute minimum 2 при x=0,3. Перегиб (2,4).
## Разбор
$f'=3(x-1)(x-3)$: знак + на (0,1), − на (1,3), + на (3,4), что классифицирует critical point. Для absolute extremum сравни f(0)=2, f(1)=6, f(3)=2, f(4)=6.

$f''=6(x-2)$ отрицательна на (0,2), положительна на (2,4); в x=2 знак меняется, f continuous, f(2)=4. Поэтому concave down слева от 2, concave up справа, перегиб (2,4).

# 6 | 3.9 | 8 | 3 | manual | 
A cube side is measured as 8.1 m, with possible error at most 0.01 m. Estimate possible error in volume using a differential.
## Ответ
Приблизительно $1.9683\ \mathrm{m}^3$ по модулю.
## Разбор
V=s³, dV=3s²ds. Подстановка s=8.1 и |ds|=0.01 даёт $3(8.1)^2(0.01)=1.9683$ м³. Относительная differential ошибка 3·0.01/8.1≈0.0037037, то есть около 0.37037%. Запрашивается именно приближённая differential оценка; точная максимальная ошибка сверху равна 8.11³−8.1³=1.970731 м³.

# 7 | 3.4,3.8 | 10 | 4 | manual | 
A rocket has height $h(t)=400t-16t^2$ meters. An observer is 1800 m from the launch site. How fast is the distance s to the rocket changing when the rocket is rising at height 2400 m?
## Ответ
$ds/dt=64$ м/с, расстояние растёт.
## Разбор
$s^2=1800^2+h^2$, следовательно $s'=hh'/s$. Из 400t−16t²=2400 получаем t=10 или 15. Условие подъёма выбирает t=10, потому что h'=400−32t=80 м/с, тогда как при 15 скорость отрицательна.

При h=2400 расстояние s=√(1800²+2400²)=3000. Поэтому s'=2400·80/3000=64 м/с. В условии смешан привычный коэффициент 16 со значениями в SI; расчёт использует ровно заданный закон высоты, без замены коэффициента на 4.9.

# 8 | 5.5,7.6,8.2,8.3,8.4,8.5,8.8 | 36 | 4,5 | manual | 
Compute: (i) $\int_0^{\pi/2}\frac{\cos x}{1+\sin^2x}dx$. (ii) $\int e^{-x}\sin x\,dx$. (iii) $\int\frac{dx}{\sqrt{1+x^2}}$. (iv) $\int\frac{9x^2-3x+1}{x^3-x^2}dx$. (v) $\int\cos2x\sin3x\,dx$. (vi) $\int_2^\infty\frac{dx}{x\sqrt{x^2-1}}$.
## Ответ
(i) π/4. (ii) $-e^{-x}(\sin x+\cos x)/2+C$. (iii) $\ln|x+\sqrt{1+x^2}|+C$. (iv) $2\ln|x|+1/x+7\ln|x-1|+C$. (v) $-\cos5x/10-\cos x/2+C$. (vi) π/6.
## Разбор
(i) u=sin x, du=cos x dx, limit 0 и 1. Integral равен $[\arctan u]_0^1=\pi/4$.

(ii) Дважды по частям: если I=∫e⁻ˣsin x dx, то I=−e⁻ˣsin x+∫e⁻ˣcos x dx, а последний integral равен −e⁻ˣcos x−I. Значит 2I=−e⁻ˣ(sin x+cos x).

(iii) x=tan θ сводит к ∫sec θ dθ. Возврат через sec θ=√(1+x²) даёт logarithm. Derivative результата равна 1/√(1+x²).

(iv) Разложение $A/x+B/x^2+C/(x-1)$ даёт B=−1, A=2, C=7. Интегрируй каждое слагаемое. Область разбивается точками 0 и 1.

(v) $\sin3x\cos2x=(\sin5x+\sin x)/2$. Интегрируй с коэффициентами частот 5 и 1.

(vi) Сначала конечный верхний limit R. На x≥2 antiderivative arccos(1/x). При R→∞ её значение стремится к π/2, а в 2 равно π/3. Разность π/6; конечный limit доказывает convergence.

# 9 | 6.1 | 8 | 5 | manual | 
The region bounded by y=x² (0≤x≤1), y=1 and the y-axis is revolved about the y-axis. Find its volume.
## Ответ
$V=\pi/2$.
## Разбор
Горизонтальное сечение при 0≤y≤1 имеет радиус x=√y и внутренний радиус 0. Метод дисков даёт $V=\pi\int_0^1(\sqrt y)^2dy=\pi\int_0^1y\,dy=\pi/2$. Это использует изученный 6.1, без необходимости метода оболочек из пропущенного 6.2.

# 10 | 6.5 | 8 | 5 | manual | 
Set up, without evaluating, the force on one side of a vertical semicircular plate of radius 5 m, resting on its diameter on the bottom of a pool 6 m deep. Water weight density is 9800 N/m³. See original page 6.
## Ответ
$F=9800\int_0^5(6-y)\,2\sqrt{25-y^2}\,dy$ Н.
## Разбор
Возьми y от дна вверх. Поверхность воды y=6, поэтому глубина полосы 6−y. Верхняя половина окружности x²+y²=25 имеет горизонтальную ширину 2√(25−y²). Сила полосы — давление 9800(6−y), умноженное на площадь 2√(25−y²)dy. Интегрируй от 0 до 5. Добавочного множителя g нет: 9800 уже weight density, а не mass density. Экзамен требует только постановку.

# 11 | 7.4 | 6 | 5 | manual | 
Solve $dy/dt=-t(y-2)^2$, y(2)=3.
## Ответ
$y(t)=2+1/(t^2/2-1)$ на $(\sqrt2,\infty)$.
## Разбор
Отдельное equilibrium y=2 не удовлетворяет данным. Для остальных разделяем: ∫(y−2)⁻²dy=−∫t dt, откуда $-1/(y-2)=-t^2/2+C$. Из t=2,y=3 получаем C=1. Решая относительно y, имеем ответ. Знаменатель обращается в ноль при ±√2, поэтому максимальный интервал, содержащий t=2, — (√2,∞). Проверка derivative даёт исходное ODE.

# 12 | 16.2,16.3 | 10 | 5 | manual | 
A 100 L tank initially contains 50 L of brine with 25 kg salt. Inflow: 1 kg/L at 4 L/s. Well-mixed outflow: 2 L/s. (i) Derive an ODE for salt amount S(t). (ii) Give S(0). (iii) Find filling time. Do not solve the ODE.
## Ответ
$S'=4-2S/(50+2t)$, S(0)=25 кг, t_full=25 с; модель до заполнения 0≤t≤25.
## Разбор
Объём V=50+(4−2)t. Вход соли 4·1=4 кг/с. Концентрация выхода S/V кг/л, значит выход соли 2S/V кг/с. Вычитание даёт ODE; оно линейно: S'+[2/(50+2t)]S=4. Начальное количество 25, а не 25/50: последнее было бы концентрацией. Условие V=100 даёт t=25. После заполнения без дополнительного описания перелива исходная модель больше не применима.

# 13 | 7.4,16.4 | 18 | 5,6 | manual | 
For the proportion p(t) who heard a rumor, 0≤p≤1 and k>0: (i) explain why p'=kp is unsuitable; (ii) why p'=kp(1−p) is reasonable; (iii) perform phase-line analysis; (iv) sketch solutions; (v) find p of fastest spread; (vi) find eventual percentage.
## Ответ
Logistic model: 0 unstable, 1 stable; на (0,1) рост. Максимальная скорость при p=1/2. Для 0<p(0)≤1 в будущем 100%; при p(0)=0 остаётся 0%.
## Разбор
(i) При p₀>0 экспоненциальное решение p₀eᵏᵗ рано или поздно превысит 1, нарушая смысл доли. (ii) Множитель p описывает распространителей, 1−p — ещё не слышавших. Правая часть положительна внутри (0,1) и обращается в ноль на физических границах.

(iii) Equilibrium p=0 и p=1. Знаки kp(1−p): отрицательный на (−∞,0), положительный на (0,1), отрицательный на (1,∞). Стрелки отходят от 0 и направлены к 1. Физическая область [0,1] сохраняется.

(iv) Горизонтальные решения 0 и 1; при 0<p₀<1 curve растут к horizontal asymptote p=1, не пересекая её. Точная форма $p(t)=1/(1+Ae^{-kt})$, A=(1−p₀)/p₀>0. Если рисуется вся S-образная curve, скорость роста сначала растёт, затем убывает; исследование знака second derivative для домашки 16.4 не требуется.

(v) Максимизируй правую часть kp(1−p) по p на [0,1]: вершина параболы p=1/2, максимальная скорость k/4. (vi) Для любой ненулевой физической начальной доли limit p=1, то есть 100%. При нулевой исходной доле модель остаётся в equilibrium 0, поэтому это исключение нужно оговорить.
