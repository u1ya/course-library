# differentiability-continuity | 3.2 | Theorem 1 | 129 | Differentiability Implies Continuity
## Hypotheses
В точке c существует конечная derivative f'(c).
## Conclusion
f continuous в c. Аналогичный результат верен для соответствующих one-sided derivative и continuity.
## Proof
При h≠0 имеем $f(c+h)-f(c)=h\,[f(c+h)-f(c)]/h$. При h→0 первый множитель стремится к 0, второй — к конечному f'(c), поэтому разность стремится к нулю.
## Worked Example
Polynomial differentiable в каждой точке, следовательно continuous в каждой точке.
## Pitfall
Обратное утверждение неверно: |x| continuous в нуле, но left-hand derivative равна −1, right-hand derivative равна 1.

# derivative-rules | 3.3 | Rule | 133,134,135,136,137 | Differentiation Rules
## Hypotheses
u,v differentiable в рассматриваемой точке. Для Quotient Rule v≠0; степени рассматриваются там, где исходное выражение differentiable.
## Conclusion
$(cu)'=cu'$, $(u+v)'=u'+v'$, $(uv)'=u'v+uv'$, $(u/v)'=(u'v-uv')/v^2$. Power Rule для целого n: $(x^n)'=nx^{n-1}$.
## Proof
Линейность следует из Limit Laws. Для Product Rule к разности u(x+h)v(x+h)−u(x)v(x) прибавляют и вычитают u(x+h)v(x), затем используют continuity u и определения derivatives. Quotient Rule получается из derivative обратной величины и Product Rule; Power Rule для натурального n — из Binomial Theorem.
## Worked Example
Для $f=(x^2+1)/(x-1)$ получаем $f'=[2x(x-1)-(x^2+1)]/(x-1)^2$ при x≠1.
## Pitfall
Derivative произведения не равна произведению derivatives; derivative частного не равна их частному.

# chain-rule | 3.6 | Theorem 2 | 160,161,162 | Chain Rule
## Hypotheses
g differentiable в x, а f differentiable в u=g(x).
## Conclusion
$[f(g(x))]'=f'(g(x))g'(x)$. Производная внешнего слоя вычисляется в значении внутреннего аргумента.
## Proof
Differentiability f означает $f(u+k)-f(u)=f'(u)k+r(k)k$ с r(k)→0 и r(0)=0. Подставь k=g(x+h)−g(x), раздели на h и используй continuity g вместе с определением g'. Такой аргумент остаётся верным даже когда k=0 для некоторых ненулевых h.
## Worked Example
$[\sin(x^2)]'=2x\cos(x^2)$. Для трёх вложенных слоёв перемножаются derivatives всех трёх.
## Pitfall
Пропуск g'(x) меняет ответ. Выражение dy/du·du/dx имеет смысл именно как формула Chain Rule.

# evt | 4.1 | Theorem 1 | 202,203 | Extreme Value Theorem
## Hypotheses
f continuous на конечном замкнутом отрезке $[a,b]$.
## Conclusion
Существуют x_min,x_max в [a,b], на которых достигаются absolute minimum и absolute maximum. Достижение может быть в нескольких точках, включая endpoints.
## Proof
Непрерывный образ compact set является compact. Compact subset ℝ ограничен и замкнут, поэтому его supremum и infimum принадлежат ему. Это даёт достижение обоих extreme values. В книге подробное доказательство через completeness не приводится; приведённый аргумент — дополнительное стандартное обоснование.
## Worked Example
Для x² на [−1,2] absolute minimum 0 в x=0, absolute maximum 4 в x=2.
## Pitfall
На открытом (0,1) функция x не достигает minimum и maximum. Без continuity либо при неограниченном интервале заключение также может нарушиться.

# fermat | 4.1 | Theorem 2 | 204,205 | First Derivative Theorem for Local Extreme Values (Fermat’s Theorem)
## Hypotheses
c — interior point domain; f имеет local maximum или local minimum в c; конечная f'(c) существует.
## Conclusion
$f'(c)=0$.
## Proof
При local maximum разность f(c+h)−f(c) неположительна для малых h. После деления на h right-hand difference quotient неположителен, left-hand — неотрицателен. Если общий конечный limit существует, он одновременно ≤0 и ≥0, следовательно равен нулю. Для minimum знаки меняются.
## Worked Example
У x² в нуле local minimum и derivative 0.
## Pitfall
Условие f'(c)=0 только необходимо: у x³ в нуле нет extremum. У |x| minimum существует без derivative; endpoint extremum тоже не обязан иметь derivative 0.

# rolle | 4.2 | Theorem 3 | 209 | Rolle’s Theorem
## Hypotheses
- $a<b$; f continuous на $[a,b]$.
- f differentiable в каждой точке $(a,b)$.
- $f(a)=f(b)$.
## Conclusion
Существует хотя бы одно $c\in(a,b)$, для которого $f'(c)=0$. В этой точке tangent line горизонтальна.
## Proof
По Extreme Value Theorem достигаются maximum и minimum. Если f постоянна, derivative равна нулю в любой interior point. Если f не постоянна, при равных endpoint values хотя бы одно extreme value достигается внутри. Fermat’s Theorem даёт derivative 0 в этой точке.
## Worked Example
Для $f=x^2-1$ на [−1,1] endpoints имеют значение 0. Производная 2x обращается в ноль при c=0, лежащем строго внутри.
## Pitfall
У |x| на [−1,1] endpoints совпадают, но differentiability в нуле нарушена. Поэтому отсутствие нулевой derivative не противоречит theorem.

# mvt | 4.2 | Theorem 4 | 210,211 | Mean Value Theorem
## Hypotheses
- $a<b$; f continuous на всём замкнутом отрезке $[a,b]$.
- f differentiable в каждой interior point $(a,b)$.
- Derivatives в endpoints a и b не требуются.
## Conclusion
Существует хотя бы одно $c\in(a,b)$, такое что $f'(c)=\frac{f(b)-f(a)}{b-a}$. Эквивалентно $f(b)-f(a)=f'(c)(b-a)$.

Instantaneous rate of change в некоторой interior point равна average rate of change на всём отрезке. Геометрически tangent line в c параллельна secant line через (a,f(a)) и (b,f(b)). Также используется название Lagrange’s Mean Value Theorem; сокращение MVT.
## Proof
Положи $m=\frac{f(b)-f(a)}{b-a}$ и вычти secant line: $h(x)=f(x)-f(a)-m(x-a)$.

h continuous на [a,b] и differentiable на (a,b), поскольку f обладает этими свойствами, а вычитаемая функция линейна. Непосредственно h(a)=h(b)=0. Поэтому Rolle’s Theorem даёт c∈(a,b), где h'(c)=0.

Так как h'(x)=f'(x)−m, получаем $f'(c)=m=\frac{f(b)-f(a)}{b-a}$. Это и требовалось доказать.
## Worked Example
Возьми f(x)=x² на [1,3]. Polynomial continuous и differentiable на нужных множествах. Average rate of change равна (9−1)/(3−1)=4. Решаем f'(c)=2c=4 и получаем c=2. Проверка 1<2<3 обязательна.

Если автомобиль прошёл 176 м за 8 секунд и его position function удовлетворяет hypotheses, в некоторый момент instantaneous velocity была 22 м/с. Это не означает, что такой velocity была во все моменты.
## Pitfall
Если хотя бы одно hypothesis нарушено, вывод не гарантирован. Для |x| на [−1,1] secant slope равен 0, но derivative равна −1 или 1 и в нуле не существует. MVT даёт existence, а не uniqueness c. При f(a)=f(b) получается Rolle’s Theorem как частный случай.

# zero-derivative | 4.2 | Corollary 1 | 211,212 | Zero Derivative Implies a Constant Function
## Hypotheses
$f'(x)=0$ во всех точках одного интервала I.
## Conclusion
Существует одна constant C, для которой f(x)=C на всём I.
## Proof
Для любых x₁<x₂ из I функция continuous на [x₁,x₂] и differentiable внутри. По MVT $f(x_2)-f(x_1)=f'(c)(x_2-x_1)=0$. Значит все значения равны.
## Worked Example
Если f'=0 на ℝ и f(−1)=3, то f=3 на ℝ.
## Pitfall
Связность интервала существенна: на ℝ\{0} можно иметь разные constants по разные стороны нуля при derivative 0 в каждой точке domain.

# equal-derivatives | 4.2 | Corollary 2 | 212 | Equal Derivatives Differ by a Constant
## Hypotheses
f'=g' во всех точках одного интервала I.
## Conclusion
f(x)=g(x)+C на I для некоторой constant C.
## Proof
Примени Zero Derivative Corollary к h=f−g, поскольку h'=0.
## Worked Example
Если f'=2x на ℝ и f(0)=3, сравни с g=x²: получаем f=x²+3.
## Pitfall
Без одного начального значения constant неизвестна. На разных компонентах domain constants могут отличаться.

# derivative-bounds | 4.2 | Corollary | 210,211,214 | Derivative Bounds from the Mean Value Theorem
## Hypotheses
f continuous на [a,b], differentiable на (a,b), a<b, и $m\le f'(x)\le M$ внутри.
## Conclusion
$m(b-a)\le f(b)-f(a)\le M(b-a)$. В частности, при |f'|≤K имеем $|f(b)-f(a)|\le K(b-a)$.
## Proof
По MVT разность f(b)−f(a) равна f'(c)(b−a). Так как b−a>0, умножение bounds m≤f'(c)≤M сохраняет порядок.
## Worked Example
Из |cos x|≤1 следует $|\sin b-\sin a|\le|b-a|$. Если f'≤1 на [1,4], то f(4)−f(1)≤3.
## Pitfall
Нельзя заменять bound на derivative в одной точке bound на всём интервале. Также нужно учитывать порядок endpoints.

# monotonicity | 4.3 | Corollary 3 | 215 | Monotonicity Theorem
## Hypotheses
f continuous на [a,b] и differentiable на (a,b). Знак f' задан на всём interior interval.
## Conclusion
Если f'>0 всюду внутри, f strictly increasing на [a,b]; если f'<0 — strictly decreasing. Неравенства f'≥0 и f'≤0 гарантируют соответственно nondecreasing и nonincreasing.
## Proof
Для любых x₁<x₂ примени MVT к [x₁,x₂]. Знак f(x₂)−f(x₁)=f'(c)(x₂−x₁) совпадает со знаком f'(c).
## Worked Example
Для x³+x derivative 3x²+1>0, поэтому функция strictly increasing на ℝ и имеет не более одного zero.
## Pitfall
Из strict increase не следует f'>0 в каждой точке: у x³ derivative 0 в нуле. Нельзя соединять интервалы, разделённые discontinuity, в один интервал монотонности.

# first-derivative-test | 4.3 | Test | 217,218 | First Derivative Test
## Hypotheses
f continuous в critical point c; differentiable в некоторой проколотой окрестности c. Знаки f' известны на каждом из двух соседних интервалов.
## Conclusion
Смена знака +→− даёт local maximum; −→+ даёт local minimum. Если знак одинаков по обе стороны, local extremum в c нет.
## Proof
Monotonicity Theorem определяет направление изменения f слева и справа. При +→− значения сначала возрастают к f(c), затем убывают от него; continuity соединяет это с точкой c. Другие случаи аналогичны.
## Worked Example
Для x³−3x знак f'=3(x−1)(x+1) даёт local maximum в −1 и local minimum в 1.
## Pitfall
Условие f'(c)=0 само по себе тип не определяет. Тест также применим к |x| в нуле: continuity есть, derivative меняет знак, хотя в самой точке отсутствует.

# concavity | 4.4 | Test | 220,221,222 | Concavity Test and Inflection Points
## Hypotheses
f differentiable на интервале; для second-derivative version существует f'' на нём.
## Conclusion
f''>0 даёт concave up, f''<0 даёт concave down. Inflection point — точка continuous graph, через которую concavity действительно меняется.
## Proof
По Monotonicity Theorem положительная f'' означает возрастание f', отрицательная — убывание f'. Это соответствует определению concavity через slopes tangent lines.
## Worked Example
Для x³ имеем f''=6x, знак меняется в нуле, поэтому (0,0) — inflection point.
## Pitfall
f''(c)=0 не гарантирует inflection point: x⁴ concave up с обеих сторон нуля. Discontinuity не является inflection point.

# second-derivative-test | 4.4 | Theorem 5 | 224 | Second Derivative Test for Local Extrema
## Hypotheses
f'' continuous в открытой окрестности c и f'(c)=0.
## Conclusion
При f''(c)>0 есть local minimum; при f''(c)<0 — local maximum. При f''(c)=0 тест не даёт заключения.
## Proof
Continuity f'' сохраняет её строгий знак в некоторой окрестности c. Если знак положителен, f' возрастает через ноль: слева отрицательна, справа положительна. First Derivative Test даёт minimum. Для отрицательного знака получается maximum.
## Worked Example
Для x²+1 в c=0 имеем f'=0, f''=2>0: local minimum со значением 1.
## Pitfall
x⁴, −x⁴, x³ имеют f'(0)=f''(0)=0, но дают соответственно minimum, maximum и отсутствие extremum.

# antiderivative-family | 4.7 | Theorem 8 | 250 | General Form of an Antiderivative
## Hypotheses
F — antiderivative f на интервале I: F'=f.
## Conclusion
Все antiderivatives имеют вид F+C, где C — arbitrary constant.
## Proof
Если G'=f, то (G−F)'=0. По MVT Corollary функция G−F постоянна на I. Обратно, derivative F+C равна f.
## Worked Example
Все antiderivatives 3x² на ℝ: x³+C. Условие F(1)=−1 даёт C=−2.
## Pitfall
На несвязной области нужны независимые constants на разных компонентах. Одно начальное условие не определяет их на всех компонентах.
