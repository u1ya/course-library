# rate-of-change | 2.1 | Definition | 56,57,58,59,60,61 | Average and Instantaneous Rates of Change
## Hypotheses
f задана на рассматриваемом интервале. Для average rate a≠b; для instantaneous rate требуется соответствующий конечный limit difference quotient.
## Conclusion
Average rate на [a,b] равна $[f(b)-f(a)]/(b-a)$. Instantaneous rate в a равна $\lim_{h\to0}[f(a+h)-f(a)]/h$ и совпадает со slope tangent line при конечном limit.
## Proof
Average rate — отношение изменения зависимой величины к изменению аргумента, то есть slope secant line. Instantaneous rate определяется как limit этих slopes при сокращении интервала к точке.
## Worked Example
Для f=x² на [1,3] average rate равна 4; instantaneous rate в x=1 равна 2.
## Pitfall
Average velocity использует displacement, а average speed — total distance traveled. Единицы rate всегда являются отношением единиц двух величин.

# derivative-definition | 3.1 | Definition | 120,121,122 | Derivative at a Point and Tangent Line
## Hypotheses
f определена около a. Limit difference quotient существует как конечное вещественное число.
## Conclusion
$f'(a)=\lim_{h\to0}[f(a+h)-f(a)]/h=\lim_{x\to a}[f(x)-f(a)]/(x-a)$. Tangent line: $y-f(a)=f'(a)(x-a)$.
## Proof
Эквивалентность двух limit forms получается заменой h=x−a. Tangent formula — point-slope equation прямой через (a,f(a)) с найденным slope.
## Worked Example
Для f=x²−5 при a=2 difference quotient равен 4+h, поэтому derivative 4, tangent line y+1=4(x−2).
## Pitfall
Infinite difference-quotient limit не является конечной derivative. Vertical tangent и cusp различаются по локальному поведению и принятому определению учебника.

# motion | 3.4 | Rule | 142,143,144,145 | Position, Velocity, Speed, and Acceleration
## Hypotheses
Position s(t) differentiable, а для acceleration требуется существование s''.
## Conclusion
Velocity v=s', speed |v|, acceleration a=v'=s''. На интервалах v≠0 speed растёт при va>0 и убывает при va<0. Разворот требует смены знака v.
## Proof
При v>0 derivative |v| равна a; при v<0 равна −a. Поэтому знак изменения speed определяется знаком va. Направление движения определяется знаком v.
## Worked Example
Для s=t³−3t на 0<t<1 velocity отрицательна, acceleration положительна: движение в отрицательную сторону с уменьшающейся speed.
## Pitfall
a>0 само по себе не означает увеличение speed. В момент v=0 может быть остановка без разворота.

# trig-derivatives | 3.5 | Rule | 152,153,154,155 | Derivatives of Trigonometric Functions
## Hypotheses
Аргумент измеряется в radians. Функция определена в рассматриваемой точке.
## Conclusion
$(\sin x)'=\cos x$, $(\cos x)'=-\sin x$, $(\tan x)'=\sec^2x$, $(\cot x)'=-\csc^2x$, $(\sec x)'=\sec x\tan x$, $(\csc x)'=-\csc x\cot x$. Для u(x) каждый результат умножается на u'.
## Proof
Для sine и cosine используй angle-addition identities в difference quotient и limits sin h/h→1, (cos h−1)/h→0. Остальные формулы следуют из Quotient Rule и Reciprocal Rule.
## Worked Example
$[\cos(3x)]'=-3\sin(3x)$; $[x\sin x]'=\sin x+x\cos x$.
## Pitfall
При degrees появляется conversion factor π/180. Формулы нельзя применять в точках, где исходная tan,sec,cot,csc не определена.

# implicit | 3.7 | Method | 166,167,168 | Implicit Differentiation
## Hypotheses
На рассматриваемой local branch уравнение F(x,y)=0 задаёт differentiable y(x). Для формулы через partial derivatives достаточно подходящих local smoothness hypotheses и F_y≠0.
## Conclusion
Дифференцируя по x с Chain Rule для каждого y, найди y'. В compact form $y'=-F_x/F_y$ при F_y≠0.
## Proof
Применение Chain Rule к F(x,y(x))=0 даёт F_x+F_y y'=0; реши это равенство относительно y'. В элементарных задачах тот же расчёт выполняется непосредственно по слагаемым.
## Worked Example
Для x²+y²=25: 2x+2yy'=0, то есть y'=−x/y. В (3,4) slope −3/4.
## Pitfall
Если y=0, деление в примере недопустимо: геометрию точки нужно проверить отдельно. При второй differentiation произведение yy' даёт (y')²+yy''.

# related-rates | 3.8 | Method | 171,172,173,174 | Related Rates
## Hypotheses
Несколько differentiable величин зависят от одного времени и связаны геометрическим либо физическим equation.
## Conclusion
Запиши связь, продифференцируй по t и лишь затем подставь мгновенные значения. Реши полученную связь для неизвестного rate.
## Proof
Chain Rule переносит изменение каждой величины на общий параметр t. Например, из x²+y²=L² с постоянным L следует xx'+yy'=0.
## Worked Example
Лестница L=5, x=3,y=4, x'=2: y'=−xx'/y=−3/2 м/с.
## Pitfall
Подстановка мгновенного значения меняющейся переменной до differentiation ошибочно превращает её в constant. Знак rate нужно интерпретировать физически.

# linearization | 3.9 | Approximation | 180,181,182,183,184,185 | Linearization and Differentials
## Hypotheses
f differentiable в a; h — малое приращение.
## Conclusion
$f(a+h)=f(a)+f'(a)h+o(h)$. Linearization $L(x)=f(a)+f'(a)(x-a)$, differential dy=f'(a)dx при dx=h. Обычно Δy≈dy, но не тождественно.
## Proof
Перенеси f'(a) из определения derivative: $[f(a+h)-f(a)-f'(a)h]/h\to0$. Это именно remainder o(h).
## Worked Example
√4.1≈2+(1/4)·0.1=2.025. Для V=s³ differential dV=3s²ds, relative error приблизительно |3ds/s|.
## Pitfall
Differential error estimate — локальное приближение, а не автоматически строгая upper bound. Для гарантии нужна дополнительная remainder estimate или анализ точного выражения.

# optimization | 4.5 | Method | 232,233,234 | Applied Optimization
## Hypotheses
Objective function и все constraints выражены через выбранную переменную с явно указанным physical domain.
## Conclusion
На compact interval для continuous objective сравни endpoints и все interior critical points. На открытом или неограниченном domain дополнительно изучи boundary limits и докажи global optimality.
## Proof
Extreme Value Theorem гарантирует достижение на compact interval. Fermat’s Theorem показывает, что interior differentiable extrema имеют derivative 0; недифференцируемые interior points тоже остаются кандидатами.
## Worked Example
При perimeter P rectangle area равна x(P/2−x), x∈[0,P/2]. Maximum в x=P/4, то есть square, area P²/16.
## Pitfall
Найти local minimum по Second Derivative Test недостаточно для global minimum. Constraints и endpoint candidates — часть решения.

# newton | 4.6 | Method | 244,245,246 | Newton’s Method
## Hypotheses
Для каждого шага f differentiable в xₙ и f'(xₙ)≠0. Для стандартной local quadratic convergence нужен sufficiently smooth f, simple root r с f'(r)≠0 и достаточно близкий старт.
## Conclusion
$x_{n+1}=x_n-f(x_n)/f'(x_n)$. Около simple root ошибка обычно удовлетворяет $e_{n+1}\approx[f''(r)/(2f'(r))]e_n^2$.
## Proof
Нуль tangent line y=f(xₙ)+f'(xₙ)(x−xₙ) даёт iteration formula. Taylor expansion около root показывает cancellation linear error и leading quadratic term при указанных hypotheses.
## Worked Example
Для x²−2 с x₀=1: x₁=3/2, x₂=17/12.
## Pitfall
Метод может выйти из domain, попасть в нулевую derivative, цикл или другой root. Маленький шаг нужно дополнять проверкой residual.

# area-sums | 5.1 | Definition | 266,267,268,269,270 | Area Estimates with Finite Sums
## Hypotheses
f≥0 на конечном отрезке; выбрано partition и sample point на каждом подотрезке.
## Conclusion
Rectangle sum ∑f(cᵢ)Δxᵢ приближает area. Lower sum использует infimum height на каждой части, upper sum — supremum. Для continuous f разность upper и lower sums стремится к нулю с partition norm.
## Proof
Каждый прямоугольник с lower height лежит под соответствующей частью графика, а upper rectangle накрывает её. Uniform continuity обеспечивает сближение высот при измельчении partition.
## Worked Example
Для x² на [0,1] с двумя равными частями left sum 1/8, right sum 5/8.
## Pitfall
Left sum не всегда lower sum: это верно для increasing f, но меняется для decreasing и не гарантируется для немонотонной.

# riemann-sums | 5.2 | Definition and formulas | 276,277,278,279,280,281,282 | Sigma Notation, Partitions, and Riemann Sums
## Hypotheses
$a=x_0<x_1<\cdots<x_n=b$, Δxᵢ=xᵢ−xᵢ₋₁, cᵢ∈[xᵢ₋₁,xᵢ].
## Conclusion
Partition norm $\|P\|=\max\Delta x_i$. Riemann sum $\sum f(c_i)\Delta x_i$. Полезные формулы: ∑₁ⁿk=n(n+1)/2, ∑₁ⁿk²=n(n+1)(2n+1)/6, ∑₁ⁿk³=[n(n+1)/2]².
## Proof
Sum k получается попарным сложением прямого и обратного порядка. Формулы квадратов и кубов можно доказать induction или telescoping соответствующих разностей степеней. Определение integral требует общего limit Riemann sums при norm→0.
## Worked Example
Для x² на [0,1] right sum равна n⁻³∑k²→1/3.
## Pitfall
Для неравномерных partitions условие n→∞ само по себе не гарантирует norm→0. В равномерном случае Δx=(b−a)/n.

# slicing | 6.1 | Formula | 332,333,334,335,336 | Volumes by Cross-Sections, Disks, and Washers
## Hypotheses
Тело имеет integrable cross-sectional area A(x), перпендикулярную выбранной оси, на a≤x≤b.
## Conclusion
$V=\int_a^b A(x)dx$. Disk method: A=πR²; Washer method: A=π(R²−r²), где 0≤r≤R — расстояния до rotation axis.
## Proof
Тонкий слой приближается цилиндром объёма A(cᵢ)Δxᵢ. Limit суммы даёт integral. Washer area получается вычитанием внутреннего disk из внешнего.
## Worked Example
Вращение 0≤x≤√y, 0≤y≤1 вокруг y-axis: V=π∫₀¹y dy=π/2.
## Pitfall
При сдвинутой оси радиус — расстояние до неё, а не просто координата. Если axis пересекает область, может потребоваться разбиение.

# arc-length | 6.3 | Formula | 351,352,353,354 | Arc Length
## Hypotheses
y=f(x), f' continuous на [a,b]. Альтернативно x=g(y) с continuous g'.
## Conclusion
$L=\int_a^b\sqrt{1+[f'(x)]^2}dx$. Для x=g(y): $L=\int_c^d\sqrt{1+[g'(y)]^2}dy$. Неотрицательный элемент ds=√(dx²+dy²).
## Proof
Приближай дугу polygonal line. Длина каждой хорды равна √(Δx²+Δy²). MVT выражает Δy через f'(ξ)Δx; limit соответствующей Riemann sum даёт формулу.
## Worked Example
Длина y=3x на [0,4] равна 4√10, совпадая с расстоянием между концами.
## Pitfall
√(q²)=|q|. При общей orientation ds содержит |dx|; длина не должна становиться отрицательной из-за порядка обхода.

# surface-area | 6.4 | Formula | 356,357,358,359 | Surface Area of Revolution
## Hypotheses
Гладкая дуга вращается вокруг фиксированной оси; r — неотрицательное расстояние до оси, ds — arc-length element. Не должно быть непредусмотренного многократного учёта одной поверхности.
## Conclusion
$S=\int2\pi r\,ds$. Вокруг x-axis для y=f(x)≥0: $S=2\pi\int f(x)\sqrt{1+[f'(x)]^2}dx$.
## Proof
Короткий прямолинейный участок при вращении образует frustum. Его lateral area равна средней окружности, умноженной на slant height. В limit это 2πr ds.
## Worked Example
Отрезок y=R, 0≤x≤h, даёт lateral cylinder area 2πRh.
## Pitfall
Замена ds на dx теряет slope factor. End caps в lateral surface integral не входят.

# work-fluid | 6.5 | Formula | 362,363,364,365,366,367 | Work, Hydrostatic Pressure, and Fluid Force
## Hypotheses
Для work F(x) — force component вдоль displacement. Для жидкости γ=ρg — weight density, h≥0 — глубина под свободной поверхностью.
## Conclusion
$W=\int F(x)dx$. Hydrostatic pressure p=γh. Для вертикальной пластины $F_{fluid}=\int\gamma h(y)w(y)dy$, где w — ширина горизонтальной полосы. Для pumping: $W=\int\gamma A(y)D(y)dy$.
## Proof
Каждый малый displacement даёт работу FΔx. Для жидкости pressure×area даёт силу полосы; при pumping weight слоя умножается на distance подъёма. Limits сумм дают integrals.
## Worked Example
Для полукруга radius 5 над дном бассейна depth 6: $F=9800\int_0^5(6-y)2\sqrt{25-y^2}dy$.
## Pitfall
9800 Н/м³ уже является weight density, поэтому повторное умножение на g ошибочно. Depth и выбранная координата y часто различаются.

# inverse-trig | 7.6 | Rule | 434,435,436,437,438,439,440,441 | Inverse Trigonometric Functions and Their Derivatives
## Hypotheses
Используются principal branches: arcsin∈[−π/2,π/2], arccos∈[0,π], arctan∈(−π/2,π/2). Для arcsec — [0,π] без π/2; derivatives берутся внутри допустимых domains.
## Conclusion
arcsin'=1/√(1−x²), arccos'=−1/√(1−x²), arctan'=1/(1+x²), arccot'=−1/(1+x²). arcsec'=1/(|x|√(x²−1)), arccsc'=−1/(|x|√(x²−1)).
## Proof
Для y=arcsin x дифференцируй sin y=x: cos y·y'=1. На principal branch cos y≥0, поэтому cos y=√(1−x²). Аналогично выводятся остальные formulas; выбор signs приводит к |x| в arcsec derivative.
## Worked Example
∫dx/(a²+x²)=a⁻¹arctan(x/a)+C при a>0.
## Pitfall
arcsin(sin x)=x только на principal interval. Отбрасывание |x| в arcsec derivative ошибочно для отрицательной ветви.

# trig-integrals | 8.3 | Method | 478,479,480,481,482 | Trigonometric Integrals
## Hypotheses
Integrand содержит powers sine/cosine либо tangent/secant на допустимом интервале.
## Conclusion
При нечётной sine power сохрани sin x dx и используй u=cos x; при нечётной cosine power сохрани cos x dx и u=sin x. При обеих чётных powers используй half-angle identities. Для secant even power выделяй sec²x dx; для подходящей odd tangent power — sec x tan x dx.
## Proof
Методы следуют из sin²+cos²=1, sec²−tan²=1, half-angle identities и Substitution Rule. Разные frequencies удобно преобразовывать product-to-sum identities.
## Worked Example
cos2x sin3x=(sin5x+sin x)/2, integral равен −cos5x/10−cos x/2+C.
## Pitfall
Это стратегия выбора substitution, а не универсальный алгоритм для любых real powers. У cot/csc derivatives имеют отрицательные signs.

# trig-substitution | 8.4 | Method | 484,485,486,487 | Trigonometric Substitution
## Hypotheses
a>0; угловая branch выбирается так, чтобы соответствующие roots и signs были правильными.
## Conclusion
Для √(a²−x²): x=a sinθ. Для √(a²+x²): x=a tanθ. Для √(x²−a²) на x≥a: x=a secθ с 0≤θ<π/2. Одновременно заменяются dx и bounds, если integral definite.
## Proof
Pythagorean identities преобразуют radical к квадрату cosine, secant или tangent. Выбранный interval определяет знак при извлечении square root.
## Worked Example
∫dx/√(1+x²) при x=tanθ сводится к ∫secθ dθ и даёт ln|x+√(1+x²)|+C.
## Pitfall
На отрицательной x-branch может требоваться иной angular interval. Перед substitution часто нужно complete the square.

# partial-fractions | 8.5 | Method | 489,490,491,492,493,494 | Partial Fraction Decomposition
## Hypotheses
Рациональная дробь сначала приведена к proper form polynomial division. Denominator разложен над ℝ на linear и irreducible quadratic factors.
## Conclusion
Для (x−a)ᵐ нужны все члены Aⱼ/(x−a)ʲ, j=1,…,m. Для irreducible q(x)ᵐ нужны (Bⱼx+Cⱼ)/q(x)ʲ для каждого j. Коэффициенты определяются polynomial identity.
## Proof
После умножения на denominator разложение становится равенством polynomials, поэтому коэффициенты степеней должны совпадать. Существование такой decomposition следует из стандартной алгебры rational functions; в задачах оно проверяется обратным приведением к общему знаменателю.
## Worked Example
$(9x^2-3x+1)/(x^2(x-1))=2/x-1/x^2+7/(x-1)$.
## Pitfall
При repeated factor нельзя оставить только старшую степень. Для irreducible quadratic нужен общий linear numerator, даже если один коэффициент позже окажется нулём.

# mixing | 16.3 | Model | 1033,1034,1035,1036 | Mixing Models and Conservation of Mass
## Hypotheses
Содержимое бака идеально перемешано; inflow/outflow rates и inflow concentration заданы. Модель используется только пока volume положителен и бак не переполнен.
## Conclusion
$V(t)=V_0+(r_{in}-r_{out})t$, $S'=r_{in}c_{in}-r_{out}S/V(t)$. Initial condition задаёт amount S(0), а не concentration S(0)/V₀.
## Proof
Conservation balance: изменение amount за малое время = inflow amount − outflow amount. Well-mixed hypothesis даёт outflow concentration S/V. После деления на Δt и limit получаем ODE.
## Worked Example
Final №12: V=50+2t, S'=4−2S/(50+2t), S(0)=25; tank full при t=25 секунд.
## Pitfall
При разных inflow/outflow объём не constant. Максимум concentration и maximum amount — разные задачи.
