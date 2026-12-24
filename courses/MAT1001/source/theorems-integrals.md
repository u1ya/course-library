# integrability | 5.3 | Theorem 1 | 285 | Integrability of Continuous Functions
## Hypotheses
f continuous на конечном [a,b]. Книжное расширение допускает ограниченную piecewise continuous f с конечным числом jump discontinuities.
## Conclusion
Определённый Riemann integral $\int_a^b f(x)dx$ существует.
## Proof
Continuous function на compact interval равномерно continuous. При достаточно мелком partition колебание высоты на каждом подотрезке мало; разность upper и lower sums становится меньше любого ε. Конечное число ограниченных jumps можно заключить в интервалы со сколь угодно малой общей длиной. Полное доказательство критерия integrability выходит за основной текст учебника.
## Worked Example
|x| на [−1,1] continuous, поэтому integrable, хотя в нуле не differentiable. Ограниченная ступенчатая функция с одним jump тоже integrable.
## Pitfall
Неограниченный integrand на конечном интервале требует improper integral; theorem нельзя применять только по continuity вне singular endpoint.

# integral-properties | 5.3 | Theorem 2 | 287,288 | Properties of Definite Integrals
## Hypotheses
f,g Riemann integrable на рассматриваемых конечных отрезках; k — constant.
## Conclusion
- $\int_b^a f=-\int_a^b f$, $\int_a^a f=0$.
- $\int_a^b(kf)=k\int_a^b f$, $\int_a^b(f\pm g)=\int_a^b f\pm\int_a^b g$.
- $\int_a^c f=\int_a^b f+\int_b^c f$ с согласованными ориентированными bounds.
- Для a<b и m≤f≤M: $m(b-a)\le\int_a^b f\le M(b-a)$.
- Для a<b и f≤g: $\int_a^b f\le\int_a^b g$. В частности, f≥0 влечёт неотрицательность integral.
## Proof
Линейность следует из линейности Riemann sums и Limit Laws. Additivity получается разделением partition в промежуточной точке. Inequalities верны для каждой соответствующей суммы и сохраняются при переходе к limit.
## Worked Example
Из 1≤1+x²≤2 на [0,1] получаем $1\le\int_0^1(1+x^2)dx\le2$; точное значение 4/3 удовлетворяет bounds.
## Pitfall
При обратном порядке bounds integral меняет знак. Integral f=0 не означает f=0: возможна компенсация signed areas.

# integral-mvt | 5.4 | Theorem 3 | 296 | Mean Value Theorem for Definite Integrals
## Hypotheses
f continuous на $[a,b]$, a<b.
## Conclusion
Существует $c\in[a,b]$, для которого $f(c)=\frac1{b-a}\int_a^b f(x)dx$. Эквивалентно $\int_a^b f(x)dx=f(c)(b-a)$. Число справа в первой формуле — average value f.
## Proof
Extreme Value Theorem даёт m=min f и M=max f. Integral bounds приводят к $m\le\frac1{b-a}\int_a^b f\le M$. Intermediate Value Theorem гарантирует достижение любого значения между m и M, в частности average value.
## Worked Example
Для f=x² на [0,1] average value равна 1/3. Подходящая точка c=1/√3.
## Pitfall
Это другая theorem, чем Mean Value Theorem for Derivatives в 4.2. Для bounded discontinuous f average value может не достигаться: ступень 0 на половине интервала и 1 на другой имеет average value 1/2, которого среди её значений нет.

# ftc1 | 5.4 | Theorem 4, Part 1 | 298,299 | Fundamental Theorem of Calculus, Part 1
## Hypotheses
f continuous на [a,b]; $F(x)=\int_a^x f(t)dt$.
## Conclusion
F continuous на [a,b], differentiable на (a,b), и $F'(x)=f(x)$ внутри. В endpoints соответствующие one-sided derivatives равны f. При переменных differentiable bounds u,v: $\frac d{dx}\int_{u(x)}^{v(x)}f(t)dt=f(v(x))v'(x)-f(u(x))u'(x)$.
## Proof
При h≠0 difference quotient F равен $\frac1h\int_x^{x+h}f(t)dt$. По continuity f все значения integrand на коротком интервале близки к f(x), значит их среднее стремится к f(x). Variable-bound formula получается как разность двух accumulation functions и Chain Rule.
## Worked Example
Для $F(x)=\int_0^{x^2}\cos t\,dt$ имеем $F'(x)=2x\cos(x^2)$.
## Pitfall
Не забывай derivative внутренней границы и минус у lower bound. Если integrand зависит также от x, эта простая формула без дополнительных членов не применяется.

# ftc2 | 5.4 | Theorem 4, Part 2 | 300 | Fundamental Theorem of Calculus, Part 2 (Evaluation Theorem)
## Hypotheses
f continuous на [a,b], а F — любая её antiderivative на этом отрезке в обычной endpoint convention.
## Conclusion
$\int_a^b f(x)dx=F(b)-F(a)$.
## Proof
По Part 1 функция $G(x)=\int_a^x f(t)dt$ имеет G'=f. По Equal Derivatives Corollary F=G+C внутри; continuity распространяет равенство на endpoints. Поэтому F(b)−F(a)=G(b)−G(a)=∫f.
## Worked Example
$\int_0^2 3x^2dx=[x^3]_0^2=8$.
## Pitfall
Подстановка endpoints в формальную antiderivative через singularity не доказывает сходимость improper integral. Сначала нужно разбить его и вычислить независимые limits.

# net-change | 5.4 | Theorem 5 | 301 | Net Change Theorem
## Hypotheses
На [a,b] F имеет continuous derivative. Эта достаточная гипотеза гарантирует применимость FTC к F'.
## Conclusion
$F(b)-F(a)=\int_a^b F'(x)dx$. Integral rate of change даёт net change величины.
## Proof
Примени FTC Part 2 к f=F', для которой F является antiderivative.
## Worked Example
Для position s(t) displacement равен $\int v(t)dt=s(b)-s(a)$, а total distance traveled равен $\int|v(t)|dt$.
## Pitfall
Нельзя заменять net change суммой изменений по модулю. Также одной differentiability без условий integrability derivative недостаточно для произвольного использования Riemann integral formula.

# substitution-indefinite | 5.5 | Theorem 6 | 309 | Substitution Rule for Indefinite Integrals
## Hypotheses
g differentiable; её range содержится в интервале I, где f continuous. F'=f на I.
## Conclusion
$\int f(g(x))g'(x)dx=F(g(x))+C$. В обозначениях u=g(x), du=g'(x)dx это $\int f(u)du$ с последующим возвратом к x.
## Proof
Chain Rule даёт $[F(g(x))]'=f(g(x))g'(x)$, поэтому F∘g — нужная antiderivative.
## Worked Example
$\int2x\cos(x^2)dx=\sin(x^2)+C$.
## Pitfall
После замены весь integrand и differential должны быть выражены через одну переменную. Отсутствующий множитель g' нельзя добавить без компенсации.

# substitution-definite | 5.6 | Theorem 7 | 314 | Substitution in Definite Integrals
## Hypotheses
g' continuous на [a,b], f continuous на range g.
## Conclusion
$\int_a^b f(g(x))g'(x)dx=\int_{g(a)}^{g(b)}f(u)du$. Monotonicity g не обязательна для этой формулы с множителем g'.
## Proof
Выбери F'=f. Chain Rule и FTC дают слева F(g(b))−F(g(a)); FTC справа даёт то же выражение.
## Worked Example
$\int_0^1 2x\sqrt{1+x^2}dx=\int_1^2\sqrt u\,du=\frac23(2^{3/2}-1)$.
## Pitfall
Нельзя оставлять x-bounds после полного перехода к u. Если g(b)<g(a), ориентированный integral уже учитывает знак.

# integral-symmetry | 5.6 | Theorem 8 | 316 | Integrals of Even and Odd Functions
## Hypotheses
f continuous на симметричном [−a,a], a>0; достаточно и integrability с нужной симметрией.
## Conclusion
Для even f: $\int_{-a}^a f=2\int_0^a f$. Для odd f: $\int_{-a}^a f=0$.
## Proof
Разбей integral в нуле и сделай u=−x в левой части. Получается $\int_0^a[f(u)+f(-u)]du$. Используй f(−u)=f(u) или f(−u)=−f(u).
## Worked Example
$\int_{-1}^1x^3dx=0$, а $\int_{-1}^1x^2dx=2/3$.
## Pitfall
Симметрия formal expression не устраняет singularity: ∫₋₁¹1/x dx не существует как обычный improper integral, хотя symmetric principal value равен 0.

# integration-parts | 8.2 | Rule | 470,471 | Integration by Parts
## Hypotheses
u,v differentiable; на конечном отрезке для применения integral formula достаточно continuity их derivatives.
## Conclusion
$\int u\,dv=uv-\int v\,du$; $\int_a^b u(x)v'(x)dx=[uv]_a^b-\int_a^b u'(x)v(x)dx$.
## Proof
Проинтегрируй Product Rule $(uv)'=u'v+uv'$ и перенеси один integral в другую часть.
## Worked Example
Для ∫x eˣdx возьми u=x, dv=eˣdx. Ответ xeˣ−eˣ+C.
## Pitfall
В improper integral сначала работают на конечном безопасном отрезке, затем вычисляют limits граничных членов и оставшегося integral.

# numerical-errors | 8.7 | Theorem 1 | 507,508 | Error Estimates for Trapezoidal and Simpson’s Rules
## Hypotheses
Для Trapezoidal Rule f'' continuous и |f''|≤K₂ на [a,b]. Для Simpson’s Rule f⁽⁴⁾ continuous и |f⁽⁴⁾|≤K₄; n — положительное чётное число равных подотрезков.
## Conclusion
$|I-T_n|\le K_2(b-a)^3/(12n^2)$; $|I-S_n|\le K_4(b-a)^5/(180n^4)$. Дополнительная стандартная Midpoint Rule bound: $|I-M_n|\le K_2(b-a)^3/(24n^2)$.
## Proof
Локальная ошибка Trapezoidal Rule на одном подотрезке длины h имеет вид −f''(ξ)h³/12; сложение n bounds даёт K₂nh³/12. Для Simpson’s Rule ошибка на паре подотрезков имеет порядок h⁵ с коэффициентом, после суммирования приводящим к 1/180. Учебник объясняет error formula для трапеций, ссылаясь на результат advanced calculus; полный вывод Simpson constant в основном тексте не дан.
## Worked Example
Если K₂=2, b−a=1, то для Trapezoidal error ≤0.001 достаточно n≥√(2/0.012), то есть n≥13.
## Pitfall
K должен ограничивать derivative на всём отрезке. Error bound — гарантия сверху, а не точная фактическая ошибка. Для Simpson число n обязано быть чётным.

# improper-p | 8.8 | Criterion | 513,514,516 | p-Integral Convergence Criteria
## Hypotheses
p — вещественное число; отдельно рассматриваются infinite endpoint и singular finite endpoint.
## Conclusion
$\int_1^\infty x^{-p}dx$ converges iff p>1. $\int_0^1x^{-p}dx$ converges iff p<1. При p=1 оба расходятся.
## Proof
При p≠1 antiderivative равна x^{1−p}/(1−p). Для infinite endpoint нужна сходимость R^{1−p} при R→∞, для нулевого endpoint — ε^{1−p} при ε→0+. При p=1 logarithm даёт divergence.
## Worked Example
∫₁∞1/x²dx=1, а ∫₀¹1/√x dx=2.
## Pitfall
Условия на p противоположны для бесконечности и нуля. До выбора критерия установи расположение problematic endpoint.

# direct-comparison | 8.8 | Theorem 2 | 518 | Direct Comparison Test
## Hypotheses
f,g continuous на [a,∞), причём 0≤f≤g на этом хвосте.
## Conclusion
Convergence ∫g влечёт convergence ∫f. Divergence ∫f влечёт divergence ∫g.
## Proof
Частичные integrals неотрицательны и возрастают с верхней границей. Если integral g конечен, partial integrals f ограничены сверху им и имеют конечный limit. Второе заключение — contrapositive первого.
## Worked Example
На x≥1: $0\le1/(x^2+1)\le1/x^2$, поэтому первый integral converges.
## Pitfall
Обратные импликации неверны: f=1/x² и g=1/x на [1,∞) дают convergence меньшего и divergence большего. Требование неотрицательности существенно.

# limit-comparison | 8.8 | Theorem 3 | 519 | Limit Comparison Test
## Hypotheses
f,g положительны и continuous на [a,∞), а $\lim_{x\to\infty}f(x)/g(x)=L$ с 0<L<∞.
## Conclusion
∫f и ∫g либо оба converge, либо оба diverge.
## Proof
На достаточно далёком хвосте L/2≤f/g≤3L/2. Значит f зажата между двумя положительными constant multiples g; два применения Direct Comparison Test дают equivalence. Изменение конечного начального участка не влияет на сходимость.
## Worked Example
Для f=(2x+1)/(x³+7), g=1/x² имеем f/g→2, следовательно ∫₁∞f converges.
## Pitfall
L=0 и L=∞ не дают двустороннего equivalence по этой формулировке; там возможны только соответствующие односторонние comparison conclusions.
