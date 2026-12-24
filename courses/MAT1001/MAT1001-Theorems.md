# limit-laws | 2.2 | Theorem 1 | 66 | Limit Laws
## Hypotheses
При $x\to c$ существуют конечные limits $f(x)\to L$ и $g(x)\to M$. Постоянный множитель k фиксирован. Для Quotient Rule требуется $M\ne0$. Для Root Rule порядок n — положительное целое; при чётном n необходимо $f(x)\ge0$ в рассматриваемой окрестности.
## Conclusion
- Sum Rule: $\lim(f+g)=L+M$; Difference Rule: $\lim(f-g)=L-M$.
- Constant Multiple Rule: $\lim kf=kL$; Product Rule: $\lim fg=LM$.
- Quotient Rule: $\lim f/g=L/M$ при $M\ne0$.
- Power Rule: $\lim f^n=L^n$; Root Rule: $\lim\sqrt[n]{f}=\sqrt[n]{L}$ при указанных domain restrictions.
## Proof
Для Sum Rule оцени $|(f+g)-(L+M)|\le|f-L|+|g-M|$ и сделай каждое слагаемое меньше $\varepsilon/2$. Для Product Rule используй $fg-LM=f(g-M)+M(f-L)$ и ограниченность f вблизи c. Если M≠0, то при достаточно близких x выполняется $|g(x)|\ge|M|/2$; это позволяет доказать Quotient Rule оценкой разности дробей. Power Rule следует повторением Product Rule, Root Rule — continuity корневой функции. Подробное обоснование limit laws в книге вынесено в Appendix A.4.
## Worked Example
Если $f\to2$, $g\to-3$, то $\lim(2f-g)/(f+g)=(4+3)/(2-3)=-7$. Знаменатель имеет ненулевой limit −1.
## Pitfall
При $g\to0$ Quotient Rule не применяется. Формы 0/0 и ∞/∞ сами по себе не определяют результат. Эти правила для конечных L,M не являются арифметикой с символом ∞.

# polynomial-limits | 2.2 | Theorem 2 | 67 | Limits of Polynomials
## Hypotheses
P — polynomial с конечными коэффициентами; c — любое вещественное число.
## Conclusion
$\lim_{x\to c}P(x)=P(c)$. Следовательно каждый polynomial continuous на всей вещественной оси.
## Proof
Для $P(x)=\sum_{j=0}^n a_jx^j$ последовательно применяются Constant Multiple, Power и Sum Rules к $\lim x=c$ и limits постоянных.
## Worked Example
$\lim_{x\to-2}(x^3-2x+1)=-8+4+1=-3$.
## Pitfall
Подстановка работает для самого polynomial. Отношение двух polynomials с нулевым знаменателем в c требует отдельного анализа.

# rational-limits | 2.2 | Theorem 3 | 67 | Limits of Rational Functions
## Hypotheses
P,Q — polynomials, причём $Q(c)\ne0$.
## Conclusion
$\lim_{x\to c}P(x)/Q(x)=P(c)/Q(c)$.
## Proof
Применяются Limits of Polynomials к числителю и знаменателю, затем Quotient Rule. Условие Q(c)≠0 также гарантирует, что знаменатель не обращается в ноль в некоторой окрестности c.
## Worked Example
$\lim_{x\to1}(x^2+2)/(x+1)=3/2$.
## Pitfall
Если Q(c)=0, theorem не даёт результата. Например, при c=1 выражения $(x^2-1)/(x-1)$ и $1/(x-1)^2$ ведут себя совершенно по-разному.

# squeeze | 2.2 | Theorem 4 | 70 | Sandwich Theorem (Squeeze Theorem)
## Hypotheses
В некоторой проколотой окрестности c выполняется $g(x)\le f(x)\le h(x)$, причём $\lim g=\lim h=L$.
## Conclusion
$\lim_{x\to c}f(x)=L$. Значения функций в самой точке c несущественны.
## Proof
Для любого ε>0 при достаточно близких x обе внешние функции лежат между L−ε и L+ε. Тогда из неравенств то же верно для f. Это ровно условие limit f=L.
## Worked Example
Из $|x\sin(1/x)|\le|x|$ следует $\lim_{x\to0}x\sin(1/x)=0$.
## Pitfall
Оба внешних limits должны совпадать. Существование предельных значений разных величин не определяет limit средней функции.

# one-sided | 2.4 | Theorem 6 | 84 | Two-Sided Limits and One-Sided Limits
## Hypotheses
f определена на открытом интервале вокруг c, возможно за исключением c. Рассматриваются конечные limits.
## Conclusion
$\lim_{x\to c}f(x)=L$ тогда и только тогда, когда $\lim_{x\to c^-}f(x)=L$ и $\lim_{x\to c^+}f(x)=L$.
## Proof
Из two-sided limit сразу получаются ограничения на каждую сторону. В обратную сторону для данного ε выбирают δ как минимум двух δ, обеспечивающих требуемую оценку слева и справа.
## Worked Example
Для $f(x)=|x|/x$ left-hand limit в нуле равен −1, right-hand limit равен 1; two-sided limit отсутствует.
## Pitfall
На endpoint области, где точек с одной стороны нет, используется доступный one-sided limit. Нельзя объявить отсутствующую часть области нулевой ветвью.

# sine-limit | 2.4 | Theorem 7 | 86,87 | Fundamental Trigonometric Limit
## Hypotheses
Угол u измеряется в radians; $u\to0$, $u\ne0$.
## Conclusion
$\lim_{u\to0}\sin u/u=1$. Следствия: $\tan u/u\to1$, $(1-\cos u)/u\to0$, $(1-\cos u)/u^2\to1/2$.
## Proof
Для 0<u<π/2 сравнение площадей вписанного треугольника, сектора и внешнего треугольника даёт $\sin u<u<\tan u$. Следовательно $\cos u<\sin u/u<1$. Sandwich Theorem даёт right-hand limit 1; чётность sin u/u переносит результат на левую сторону. Для последнего следствия используется $1-\cos u=2\sin^2(u/2)$.
## Worked Example
$\lim_{x\to0}\sin(5x)/(3x)=\frac53\lim\sin(5x)/(5x)=5/3$.
## Pitfall
Без radian measure значение limit меняется. Подстановка 0 в исходную дробь не является вычислением limit.

# continuity-laws | 2.5 | Theorem 8 | 94 | Properties of Continuous Functions
## Hypotheses
f и g continuous в c. Для частного требуется g(c)≠0. Для корней соблюдаются соответствующие domain restrictions в окрестности c.
## Conclusion
Continuous в c остаются f+g, f−g, kf, fg, f/g, положительные целые степени f и допустимые корни из f.
## Proof
Для каждого выражения подставь $\lim f=f(c)$ и $\lim g=g(c)$ в Limit Laws. Полученный limit совпадает со значением нового выражения в c.
## Worked Example
$(x^2+1)/(x+2)$ continuous всюду, кроме x=−2. Корень $\sqrt{x+1}$ continuous относительно domain [−1,∞).
## Pitfall
Сокращение множителей может дать continuous extension, но не возвращает исключённую точку в исходный domain автоматически.

# continuity-composition | 2.5 | Theorem 9 | 94 | Compositions of Continuous Functions
## Hypotheses
f continuous в c, g continuous в f(c). Композиция определена в рассматриваемой окрестности.
## Conclusion
$g\circ f$ continuous в c: $\lim_{x\to c}g(f(x))=g(f(c))$.
## Proof
Из continuity f следует f(x)→f(c). Применение Limits of Continuous Functions к внешней g завершает доказательство. В ε–δ форме сначала выбирают допустимую близость аргумента g, затем обеспечивают её с помощью continuity f.
## Worked Example
$\sin(x^2+1)$ continuous на ℝ как композиция polynomial и sine.
## Pitfall
Недостаточно знать continuity внешней функции где-то ещё: она нужна именно в точке f(c).

# continuous-limits | 2.5 | Theorem 10 | 95,96 | Limits of Continuous Functions
## Hypotheses
$f(x)\to b$ при x→c, а g continuous в b.
## Conclusion
$\lim_{x\to c}g(f(x))=g(b)$. Определённость f(c) для этого не обязательна.
## Proof
Заданный ε для значений g задаёт по continuity g некоторую допустимую близость её аргумента к b. По limit f(x)→b такая близость выполняется при достаточно близких x к c. Если f(x)=b для некоторых x, требуемая оценка там выполняется автоматически.
## Worked Example
Если f(x)→0, то e^{f(x)}→1; если f(x)→4 и f≥0 вблизи точки, то √f(x)→2.
## Pitfall
При discontinuity g в b перенос limit через g может быть неверным.

# ivt | 2.5 | Theorem 11 | 96,97 | Intermediate Value Theorem
## Hypotheses
f continuous на замкнутом отрезке $[a,b]$. Число N лежит между f(a) и f(b).
## Conclusion
Существует $c\in[a,b]$ с f(c)=N. Если N строго между endpoint values, c лежит внутри (a,b). При противоположных знаках f(a),f(b) внутри есть zero.
## Proof
Для случая f(a)<N<f(b) можно делить отрезок пополам и сохранять половину с нужной сменой знака f−N. Вложенные отрезки имеют общую точку c по completeness ℝ; continuity даёт f(c)=N. Учебник использует theorem без подробного доказательства через completeness.
## Worked Example
Для f=x³+x−1 имеем f(0)=−1 и f(1)=1, поэтому zero находится в (0,1). Для uniqueness дополнительно заметь f'=3x²+1>0.
## Pitfall
Theorem гарантирует existence, но не uniqueness. У 1/x при смене знака через ноль continuity отсутствует, поэтому такой аргумент неприменим.

# infinity-laws | 2.6 | Theorem 12 | 103 | Limit Laws at Infinity
## Hypotheses
x→+∞ или x→−∞, а f и g имеют конечные limits L и M. Остальные ограничения такие же, как в Limit Laws, включая M≠0 для частного.
## Conclusion
Алгебра Limit Laws сохраняется при замене конечной точки c на +∞ или −∞.
## Proof
В ε–δ доказательствах условие близости к c заменяется принадлежностью достаточно далёкому хвосту области. Оценки сумм, произведений и частных остаются теми же.
## Worked Example
$\lim_{x\to\infty}(5x^2+8x-3)/(3x^2+2)=5/3$ после деления на x².
## Pitfall
Это theorem о limits при бесконечно удалённом аргументе, а не разрешение применять конечную арифметику к L=∞. При корнях помни √(x²)=|x|.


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
