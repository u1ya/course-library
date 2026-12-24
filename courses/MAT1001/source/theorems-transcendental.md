# inverse-derivative | 7.1 | Theorem 1 | 392,393 | Derivative Rule for Inverses
## Hypotheses
f имеет interval I как domain и differentiable на I, причём f'(x) нигде не равна нулю. В локальной версии дополнительно фиксируют inverse branch около a и требуют f'(a)≠0.
## Conclusion
Inverse function differentiable на своём domain, и $ (f^{-1})'(b)=1/f'(f^{-1}(b))$. При b=f(a) получаем $(f^{-1})'(f(a))=1/f'(a)$.
## Proof
Приращение inverse даёт отношение (x−a)/(f(x)−f(a)). Когда b→f(a), continuity inverse обеспечивает x→a; обратное отношение стремится к 1/f'(a). Ненулевая derivative необходима для конечного результата. На interval нигде не нулевая derivative имеет постоянный знак по Darboux property derivatives, что обеспечивает strict monotonicity и inverse; можно также явно предположить one-to-one, как обычно делают в локальном применении.
## Worked Example
Для f=eˣ+x³+x имеем f(0)=1, f'(0)=2; следовательно (f⁻¹)'(1)=1/2.
## Pitfall
f⁻¹ не равно 1/f. В знаменателе нужна derivative в x=f⁻¹(b), а не в самом b.

# logarithm-laws | 7.2 | Theorem 2 | 399,400 | Algebraic Properties of the Natural Logarithm
## Hypotheses
b>0, x>0. В исходной формулировке 7.2 Power Rule сначала доказывается для rational r; после определения real powers в 7.3 оно верно для любого вещественного r.
## Conclusion
ln(bx)=ln b+ln x; ln(b/x)=ln b−ln x; ln(1/x)=−ln x; ln(xʳ)=r ln x.
## Proof
При фиксированном b функции ln(bx) и ln x имеют одинаковую derivative 1/x. По Equal Derivatives Corollary разность constant; подстановка x=1 даёт ln b. Quotient и Reciprocal Rules следуют из Product Rule. Для rational power используй алгебру степеней; real case получается из xʳ=e^{r ln x}.
## Worked Example
ln(8x²)=3 ln2+2 ln x при x>0.
## Pitfall
ln(a+b) не равно ln a+ln b. У real logarithm аргумент должен быть положителен.

# exponential-laws | 7.3 | Theorem 3 | 407,408 | Algebraic Laws of the Natural Exponential
## Hypotheses
x,x₁,x₂ — вещественные числа. Первоначально power law формулируется для rational r; стандартное определение real powers расширяет его.
## Conclusion
$e^{x_1}e^{x_2}=e^{x_1+x_2}$, $e^{-x}=1/e^x$, $e^{x_1}/e^{x_2}=e^{x_1-x_2}$, $(e^x)^r=e^{rx}$.
## Proof
Применяя ln к произведению положительных e^{x₁},e^{x₂}, получаем x₁+x₂. Invertibility ln даёт первое равенство; остальные следуют из него и определения inverse powers.
## Worked Example
e^{3x}/eˣ=e^{2x}. Для a>0 имеем aˣ=e^{x ln a} и derivative aˣ ln a.
## Pitfall
e^{x+y} — произведение, а не сумма eˣ+eʸ. Real variable base uᵛ в стандартном logarithmic definition требует u>0.

# e-limit | 7.3 | Theorem 4 | 409 | The Number e as a Limit
## Hypotheses
u→0, u≠0 и 1+u>0.
## Conclusion
$\lim_{u\to0}(1+u)^{1/u}=e$. Следствия: $(1+1/n)^n\to e$ и $(1+r/n)^n\to e^r$.
## Proof
Положи y=(1+u)^{1/u}. Тогда ln y=ln(1+u)/u→1, поскольку derivative ln в 1 равна 1. Continuity exponential возвращает y→e. Аргумент не зависит от L’Hôpital’s Rule и не является круговым доказательством.
## Worked Example
При x→−∞ подстановка u=1/x даёт $(1+1/x)^x\to e$, как в Final 2025 №1(iv).
## Pitfall
1^∞ — indeterminate form. Нужно анализировать logarithm, а не просто заменять основание его limit 1.

# lhopital | 7.5 | Theorem 5 | 426,427,428,429,431,432 | L’Hôpital’s Rule
## Hypotheses
Книжная базовая версия: f(a)=g(a)=0, f,g differentiable на открытом интервале вокруг a, а g'(x)≠0 при x≠a. Для обычной расширенной версии допускаются 0/0 или ∞/∞ в проколотой односторонней окрестности конечного или бесконечного endpoint; f,g differentiable там и g'≠0.

В обеих версиях должен существовать конечный или бесконечный limit f'/g' в рассматриваемом направлении.
## Conclusion
$\lim f/g=\lim f'/g'$ при выполнении соответствующих hypotheses.
## Proof
В 0/0 case продолжи f,g нулевыми значениями в a. Cauchy’s Mean Value Theorem на промежутке между a и x даёт f(x)/g(x)=f'(cₓ)/g'(cₓ), где cₓ лежит между a и x. При x→a также cₓ→a, поэтому limit совпадает. Для ∞/∞ и infinite endpoints нужны дополнительные оценки; основной учебник обсуждает расширения отдельно, а не выводит их из подстановки ∞.
## Worked Example
$\lim_{x\to0}(e^x-1)/x=\lim e^x/1=1$. При повторном применении сначала снова проверяют наличие indeterminate form.
## Pitfall
Берут f'/g', а не derivative частного (f/g)'. Если limit f'/g' не существует, это ещё не доказывает отсутствие исходного limit. Формы 0·∞, ∞−∞ и variable powers сначала преобразуют.

# cauchy-mvt | 7.5 | Theorem 6 | 430,431 | Cauchy’s Mean Value Theorem
## Hypotheses
f,g continuous на [a,b] и differentiable на (a,b), a<b. Книжная quotient version дополнительно требует g'(x)≠0 во всех interior points.
## Conclusion
Существует $c\in(a,b)$, для которого $\frac{f'(c)}{g'(c)}=\frac{f(b)-f(a)}{g(b)-g(a)}$.

В общей cross-multiplied version без деления: $[g(b)-g(a)]f'(c)=[f(b)-f(a)]g'(c)$. Для неё условие g'≠0 не нужно.
## Proof
Если g'≠0 внутри, Rolle’s Theorem исключает g(a)=g(b). Положи $K=[f(b)-f(a)]/[g(b)-g(a)]$ и $h(x)=f(x)-f(a)-K[g(x)-g(a)]$. Тогда h(a)=h(b)=0, h continuous на отрезке и differentiable внутри. Rolle даёт h'(c)=f'(c)−Kg'(c)=0. Деление на ненулевую g'(c) завершает quotient version.

Для cross-multiplied version примени Rolle к $H(x)=[g(b)-g(a)]f(x)-[f(b)-f(a)]g(x)$; у H одинаковые endpoint values.
## Worked Example
Для f(x)=x², g(x)=x на [1,3] имеем f'/g'=2c и отношение increments 8/2=4. Поэтому c=2. При g(x)=x всегда получается обычная Mean Value Theorem.
## Pitfall
Нельзя делить на g'(c) или g(b)−g(a), не проверив их ненулевость. Theorem используется в доказательстве L’Hôpital’s Rule, поэтому её нельзя пропускать как отдельное утверждение.

# little-o | 7.8 | Definition and implication | 454,455,456,457 | Little-o, Big-O, and Relative Growth
## Hypotheses
Рассматривается один и тот же limit point a, конечный либо бесконечный. Сравниваемые выражения определены в соответствующей проколотой окрестности.
## Conclusion
f=o(g) означает f/g→0, если g≠0 там; эквивалентная inequality definition допускает нули g. f=O(g) означает |f|≤C|g| в некоторой окрестности. Из little-o следует big-O, обратное неверно. При x→∞: $(\ln x)^c=o(x^a)$ и $x^a=o(e^{bx})$ для a,b,c>0.
## Proof
Из f/g→0 следует eventual bound |f/g|≤1. Growth comparisons доказываются с помощью logarithms и L’Hôpital’s Rule; положительная power eventually доминирует любую фиксированную power ln x, а exponential — любую fixed power x.
## Worked Example
1/x−1/x²=O(1/x) при x→∞, но не o(1/x), поскольку ratio→1.
## Pitfall
Нужно указывать направление limit. Из f=O(g) не следует f/g→1, а little-o нельзя произвольно подставлять в разности с cancellation leading terms.

# ode-linear | 16.2 | Method | 1024,1025,1026,1027 | Integrating Factor for a First-Order Linear Equation
## Hypotheses
Уравнение приведено к y'+P(x)y=Q(x) на интервале I, где P,Q continuous. Начальная точка x₀ лежит в I.
## Conclusion
При $\mu=e^{\int P(x)dx}$ выполняется $(\mu y)'=\mu Q$. Поэтому $y=\mu^{-1}(\int\mu Q\,dx+C)$. Начальное значение определяет unique solution на I.
## Proof
По Chain Rule μ'=Pμ. Product Rule даёт (μy)'=μ(y'+Py)=μQ. Integrate и используй μ>0. Uniqueness следует потому, что разность двух решений удовлетворяет (μz)'=0 и нулевому initial value.
## Worked Example
Для y'+2y=eˣ, y(0)=1 получаем μ=e²ˣ и y=eˣ/3+(2/3)e⁻²ˣ.
## Pitfall
Перед выбором P нужно разделить на coefficient перед y', сохранив intervals, где он ненулевой. Нельзя перепутать знак P.

# ode-separation | 7.4 | Method | 415,416,417 | Separation of Variables
## Hypotheses
y'=g(x)h(y) и на рассматриваемой непостоянной ветви h(y)≠0. Равновесия h(y)=0 проверяются отдельно.
## Conclusion
$\int dy/h(y)=\int g(x)dx+C$, с последующим определением branch, initial constant и maximal interval.
## Proof
На допустимом участке Chain Rule для antiderivative H'=1/h даёт [H(y(x))]'=g(x). Integrate. Обратная проверка differentiation обязательна, особенно при извлечении корней.
## Worked Example
y'=ky даёт y=Ceᵏˣ; нулевое equilibrium тоже входит при C=0. Для y'=y² решение y=−1/(x+C), а y=0 нужно добавить отдельно.
## Pitfall
Деление на h теряет constant solutions. Начальную ветвь нельзя продолжать через полюс formal expression.

# euler-method | 16.1 | Method | 1019,1020,1021 | Euler’s Method
## Hypotheses
Для y'=F(x,y), y(x₀)=y₀ выбраны шаг h и точки, где F определена. Для стандартной convergence guarantee достаточно гладкости решения и локального Lipschitz condition по y на нужной области.
## Conclusion
$x_{n+1}=x_n+h$, $y_{n+1}=y_n+hF(x_n,y_n)$. При стандартных smoothness hypotheses global error на фиксированном промежутке O(h), local truncation error O(h²).
## Proof
Linearization точного решения даёт y(x+h)=y(x)+hy'(x)+O(h²). Euler отбрасывает remainder и использует F(xₙ,yₙ) вместо точного slope. Устойчивость накопления ошибок нужна для перехода от local к global order.
## Worked Example
Для y'=y, y₀=1, h=0.1: y₁=1.1, y₂=1.21.
## Pitfall
Slope берётся в старой точке (xₙ,yₙ), а не после обновления одной из координат. Численный результат не является точной формулой решения.

# ode-stability | 16.4 | Test | 1037,1038,1039,1040 | Phase-Line Analysis and Equilibrium Stability
## Hypotheses
Для autonomous ODE y'=F(y) предполагаются continuity F и подходящие local uniqueness hypotheses около рассматриваемых решений. Equilibria удовлетворяют F(y*)=0.
## Conclusion
Знак F определяет increase/decrease решений. Стрелки к equilibrium с обеих сторон дают asymptotic stability; от него с обеих сторон — instability; притяжение только с одной стороны даёт semistability. Если F differentiable и F'(y*)<0, equilibrium asymptotically stable; если F'(y*)>0, unstable.
## Proof
Знак y'=F(y) задаёт направление движения по phase line. Local uniqueness не позволяет пересечь equilibrium за конечное время. Для simple equilibrium знак F вблизи y* определяется линейным членом F'(y*)(y−y*); это даёт derivative test.
## Worked Example
Для p'=kp(1−p), k>0, equilibria 0 и 1. Ноль unstable, единица asymptotically stable. При 0<p₀<1 решение возрастает к 1.
## Pitfall
F'(y*)=0 не решает вопрос: нужно исследовать знаки F. Для назначенной домашки 16.4 second derivative анализ решений не требуется.
