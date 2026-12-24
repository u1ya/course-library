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
