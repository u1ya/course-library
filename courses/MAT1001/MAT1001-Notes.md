# 2.1 | Rates of Change and Tangent Lines to Curves
Average rate of change · secant · tangent · instantaneous velocity

## Average Rate of Change
Для function $y=f(x)$ на отрезке $[a,b]$, $a<b$, средняя скорость равна $\frac{\Delta y}{\Delta x}=\frac{f(b)-f(a)}{b-a}$. Геометрически это slope secant line через две точки графика. Единицы измерения — единицы величины f, делённые на единицы x. Average rate of change положения может быть отрицательной; average speed использует distance traveled.

При $b=a+h$ difference quotient имеет вид $\frac{f(a+h)-f(a)}h$, где $h\ne0$. Отрицательное h соответствует приближению к a слева.

## Tangent Line and Instantaneous Velocity
Slope tangent line определяется предельным положением secant line: $m=\lim_{h\to0}\frac{f(a+h)-f(a)}h$, если limit конечен. Уравнение tangent line: $y-f(a)=m(x-a)$. Tangent line может пересекать график в других точках и даже проходить через него в точке касания.

Если $s(t)$ — координата, то $v(t)=\lim_{h\to0}\frac{s(t+h)-s(t)}h$ — instantaneous velocity. По графику сначала оценивают slope нескольких близких secant line, затем их предельное значение. Таблица даёт оценку, а не доказательство существования limit.

## Worked Example from the Definition
Пусть $f(x)=x^2-5$, $a=2$. Тогда $\frac{f(2+h)-f(2)}h=\frac{4h+h^2}h=4+h$ при ненулевом h. Поэтому $m=4$, $f(2)=-1$, tangent line $y+1=4(x-2)$. Сокращение на h выполняется до перехода к limit.

## Problem-Solving Strategy
Для интервала вычисли два значения function и отношение приращений. Для tangent line найди difference quotient, упрости его, вычисли limit и только затем запиши уравнение прямой. Для экспериментального графика обязательно укажи масштаб осей и единицы ответа. Вертикальные и неоднозначные tangent line подробно рассматриваются в 3.1–3.2.

# 2.2 | Limit of a Function and Limit Laws
Limit laws · polynomial and rational limits · sandwich theorem

## Meaning of a Limit
Запись $\lim_{x\to a}f(x)=L$ говорит о значениях f при приближении x к a через точки domain, отличные от a. Значение $f(a)$ может отсутствовать или отличаться от L. Существование $f(a)$ также не гарантирует существования limit.

Limit, если он существует, единственен. Если два различных кандидата L и M были бы limit, достаточно взять непересекающиеся малые окрестности этих чисел: близкие к a значения f не могут одновременно принадлежать обеим.

## Limit Laws
При $f(x)\to L$ и $g(x)\to M$, где L и M конечны, limit суммы, разности и произведения равны соответственно $L+M$, $L-M$ и $LM$. Постоянный множитель выносится. Для частного дополнительно необходимо $M\ne0$: тогда limit равен $L/M$.

Степени с целыми положительными показателями переходят в limit. Для корней учитывай domain и существование соответствующего вещественного корня; для чётного корня нужен неотрицательный аргумент. Polynomial вычисляют прямой подстановкой, rational function — если знаменатель в точке не равен нулю.

## The Indeterminate Form 0/0
Это сигнал преобразовать выражение, а не готовый ответ. Используй factorization, combining over a common denominator и conjugate expression. Если function совпадают в проколотой окрестности a, их limit в a совпадают, даже когда значения в самой точке различны.

Например, $\lim_{x\to5}\frac{x-5}{x^2-25}=\lim_{x\to5}\frac1{x+5}=\frac1{10}$. Равенство дробей здесь используется лишь при $x\ne5$.

## Sandwich Theorem (Squeeze Theorem)
Если $g(x)\le f(x)\le h(x)$ в некоторой проколотой окрестности a и $g(x)\to L$, $h(x)\to L$, то $f(x)\to L$. Для $x\sin(1/x)$ имеем $-|x|\le x\sin(1/x)\le|x|$, поэтому limit в нуле равен нулю.

Из строгого неравенства $f(x)<g(x)$ нельзя заключать строгое неравенство limit: например, $0<x^2$ при ненулевом x, но оба limit равны нулю. По графику limit читают по приближению curve, а не по закрашенной точке.

# 2.4 | One-Sided Limits
Left-hand limit · right-hand limit · trigonometric limits

## Left-Hand and Right-Hand Limits
$\lim_{x\to a^-}f(x)$ использует только $x<a$, а $\lim_{x\to a^+}f(x)$ — только $x>a$. Двусторонний конечный limit существует тогда и только тогда, когда оба one-sided limit существуют и равны одному и тому же конечному числу.

Для piecewise-defined function сначала выбери формулу на каждой стороне. Значение в точке стыка не влияет на limit. Для $|x-a|/(x-a)$ слева получается −1, справа 1, поэтому общего limit нет. На границе domain естественен только доступный one-sided limit.

## Oscillation and Step Functions
Function $\sin(1/x)$ не имеет limit при $x\to0^+$: существуют приближающиеся к нулю последовательности с её значениями 1 и −1. Но множитель, стремящийся к нулю, может подавить колебания: $\sqrt{x}\sin(1/x)\to0$ справа по Sandwich Theorem.

Для целого n function $\lfloor x\rfloor$ имеет left-hand limit $n-1$ и правый n. Не заменяй целую часть самим x до анализа стороны приближения.

## The Fundamental Trigonometric Limit
В радианах $\lim_{u\to0}\frac{\sin u}{u}=1$. Геометрическое доказательство для $0<u<\pi/2$ сравнивает площади треугольников и сектора: $\sin u<u<\tan u$, откуда $\cos u<\sin u/u<1$. Зажатие и чётность отношения дают двусторонний результат.

Следствия: $\lim_{u\to0}\frac{\tan u}{u}=1$, $\lim_{u\to0}\frac{1-\cos u}{u}=0$, $\lim_{u\to0}\frac{1-\cos u}{u^2}=\frac12$. Последнее получается из $1-\cos u=2\sin^2(u/2)$.

## Scaling and a Worked Example
При постоянных $A,B$ и $B\ne0$: $\lim_{x\to0}\frac{\sin Ax}{\sin Bx}=A/B$. Для доказательства выдели отношения $\sin(Ax)/(Ax)$ и $\sin(Bx)/(Bx)$. Например, $\lim_{x\to0}\frac{\tan3x}{\sin8x}=3/8$.

При composition сначала убедись, что внутренний аргумент действительно стремится к нулю. Формулы основного limit требуют radian measure.

# 2.5 | Continuity
Continuity · removable and jump discontinuities · Intermediate Value Theorem

## Three Conditions for Continuity
Function continuous в a, если определено $f(a)$, существует конечный limit $\lim_{x\to a}f(x)$ и он равен $f(a)$. На концах отрезка используют continuity справа и слева соответственно. Continuity на множестве проверяют относительно его domain.

Removable discontinuity означает существование конечного limit при отсутствующем или неверном значении f(a). При скачке конечные one-sided limit различны. Бесконечное поведение и незатухающие колебания также нарушают continuity.

## Continuity Laws and Composition
Сумма, разность и произведение continuous function continuous; частное — при ненулевом знаменателе. Polynomial continuous всюду, rational function — на своей domain. Trigonometric function continuous там, где определены.

Если g continuous в a и f continuous в $g(a)$, то $f\circ g$ continuous в a. Более общая форма: при $g(x)\to L$ и continuity f в L имеем $f(g(x))\to f(L)$.

## Intermediate Value Theorem
Если f continuous на $[a,b]$ и число N лежит между $f(a)$ и $f(b)$, существует $c\in[a,b]$ с $f(c)=N$. Для N строго между концами c лежит внутри. В частности, противоположные знаки на концах гарантируют корень внутри.

Теорема даёт существование, но не единственность. Для единственности позднее можно доказать строгую monotonicity или применить Rolle’s Theorem. Если continuity нет, смена знака не гарантирует корень: пример $1/x$ на отрезке, пересекающем ноль.

## Continuous Extension and Parameters
Чтобы продолжить function в a, определи $f(a)$ равным её конечному limit. Например, $(x^2-9)/(x-3)$ продолжается значением 6 при $x=3$. Для piecewise-defined function при стыке приравняй left-hand limit, right-hand limit и значение в точке. Пример: ветви $x^2-1$ при $x<3$ и $2ax$ при $x\ge3$ continuous стыкуются при $8=6a$, то есть $a=4/3$.

# 2.6 | Limits Involving Infinity; Asymptotes of Graphs
Infinite limits · limits at infinity · horizontal and vertical asymptotes

## Infinite Limits and Limits at Infinity
$f(x)\to+\infty$ при $x\to a$ означает, что значения f превышают любой заданный положительный порог при достаточно близких к a допустимых x. Это не конечный вещественный limit. Limit при $x\to+\infty$ описывает поведение далеко справа; при $x\to-\infty$ — далеко слева.

Прямая $x=a$ — vertical asymptote, если хотя бы один one-sided limit бесконечен. Прямая $y=L$ — horizontal asymptote, если limit f при одном из направлений бесконечности равен конечному L. График может пересекать horizontal asymptote.

## Signs and Dominant Powers
Для rational function вблизи нуля знаменателя сначала сократи общие множители, затем проверь знаки слева и справа. Нуль знаменателя сам по себе не гарантирует vertical asymptote: у $(x^2-1)/(x-1)$ в единице дырка.

При бесконечности дели числитель и знаменатель на старшую степень x в знаменателе. Если степень числителя меньше — limit 0; степени равны — отношение старших коэффициентов; если больше — конечной horizontal asymptote нет, дальнейший анализ требует старших членов и знака x.

## Radicals and Oblique Asymptotes
Всегда $\sqrt{x^2}=|x|$. Поэтому $\sqrt{x^2+1}/x$ стремится к 1 справа и −1 слева. Для разностей близких корней используй сопряжённое: $\sqrt{x^2+1}-x=1/(\sqrt{x^2+1}+x)$, что стремится к нулю при $x\to+\infty$.

Если $f(x)-(mx+b)\to0$, прямая $y=mx+b$ — oblique asymptote. Например, $\frac{x^2+1}{x-1}=x+1+\frac2{x-1}$ даёт $y=x+1$. При наличии limit можно найти $m=\lim f(x)/x$, затем $b=\lim(f(x)-mx)$.

## Indeterminate Forms and Common Errors
Записи $\infty-\infty$, $0\cdot\infty$ и $\infty/\infty$ не определяют ответ. Преобразуй выражение и вычисляй limit. Знак бесконечного результата зависит от стороны, степени и коэффициентов; например, $1/x$ имеет разные бесконечные one-sided limit в нуле.

# 3.1 | Tangent Lines and the Derivative at a Point
Derivative at a point · difference quotient · vertical tangent

## Definition and Equivalent Forms
Derivative $f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}h$ существует как вещественное число, когда limit конечен. Эквивалентная запись: $f'(a)=\lim_{x\to a}\frac{f(x)-f(a)}{x-a}$. Это slope tangent line и instantaneous rate of change.

Если limit конечен, tangent line имеет уравнение $y=f(a)+f'(a)(x-a)$. Normal line при ненулевой derivative имеет slope $-1/f'(a)$. Если tangent line горизонтальна, normal line вертикальна.

## Differentiation from the Definition
Для $f(x)=1/x$, $a\ne0$, difference quotient равно $-1/[a(a+h)]$, поэтому $f'(a)=-1/a^2$. Для корней умножай на сопряжённое; например, derivative $\sqrt{x}$ в положительной точке равна $1/(2\sqrt a)$.

Разность $f(a+h)-f(a)$ нужно раскрывать с правильными скобками. Подстановка $h=0$ в исходную дробь даёт 0/0, поэтому сначала упрощают выражение при ненулевом h.

## Vertical Tangents and Cusps
Если f continuous в a и difference quotient стремится к одной и той же знаковой бесконечности с обеих сторон, в принятом здесь определении vertical tangent есть $x=a$. При этом конечной derivative нет. Для $x^{1/3}$ отношение в нуле стремится к $+\infty$.

Для $x^{2/3}$ отношения стремятся к разным знаковым бесконечностям; учебник описывает такую точку как cusp и не считает её vertical tangent в этом определении. Discontinuity function также нельзя автоматически объявлять vertical tangent по одному большому slope secant line.

# 3.2 | The Derivative as a Function
Differentiability · one-sided derivatives · higher derivatives

## Domain of the Derivative
Формула $f'(x)=\lim_{h\to0}[f(x+h)-f(x)]/h$ задаёт новую function на тех x, где этот limit конечен. Её domain может быть меньше области f. Левая и правая derivative определяются соответствующими ограничениями на h; внутри интервала differentiability равносильна их конечности и равенству.

## Differentiability Implies Continuity
Если f differentiable в a, то $f(a+h)-f(a)=h\,[f(a+h)-f(a)]/h\to0$, следовательно f continuous в a. Обратное неверно: $|x|$ continuous в нуле, но имеет derivative −1 слева и 1 справа.

Основные препятствия: discontinuity, угол, cusp и vertical tangent. Отсутствие derivative не означает отсутствие continuity. На концах отрезка при необходимости используются one-sided derivative.

## Reading the Graph of a Derivative
Там, где f растёт, derivative обычно положительна; где убывает — отрицательна. Horizontal tangent соответствуют нулям derivative. Чем круче подъём, тем больше положительное значение. Slope $f'$ уже описывает second derivative.

Нельзя восстанавливать высоту f по одному графику $f'$ без начального значения: function, различающиеся постоянной, имеют одну derivative.

## Higher-Order Derivatives
$f''=(f')'$, $f'''=(f'')'$, $f^{(n)}=(f^{(n-1)})'$. Для положения s derivative $s'$, $s''$, $s'''$ — скорость, acceleration и rate of change acceleration. Единицы каждой следующей derivative дополнительно делятся на единицу независимой переменной.

При стыковке piecewise-defined function сначала обеспечь continuity, затем сравни one-sided derivative. Совпадения формул derivative без совпадения значений function недостаточно.

# 3.3 | Differentiation Rules
Power rule · product rule · quotient rule · higher derivatives

## Linearity and the Power Rule
Для differentiable u и v: $(cu)'=cu'$, $(u\pm v)'=u'\pm v'$, константа имеет нулевую derivative. Power Rule $(x^n)'=nx^{n-1}$ сначала доказывается для целых положительных n; расширения применяются на области, где соответствующая вещественная степень определена и differentiable.

Для натурального n Binomial Theorem показывает, что в $(x+h)^n-x^n$ первый член после деления на h равен $nx^{n-1}$, а остальные содержат h и исчезают в limit.

## Product Rule and Quotient Rule
$(uv)'=u'v+uv'$. Доказательство: к числителю difference quotient прибавляют и вычитают $u(x+h)v(x)$, затем используют limit и continuity. Для трёх множителей дифференцируют каждый по очереди: $(uvw)'=u'vw+uv'w+uvw'$.

При $v\ne0$: $(u/v)'=(u'v-uv')/v^2$. Порядок в числителе существенен. Derivative частного не равна частному derivative, а derivative произведения — произведению derivative.

## Worked Example and Verification
Для $f(x)=\frac{x^2+1}{x-1}$ получаем $f'(x)=\frac{2x(x-1)-(x^2+1)}{(x-1)^2}=\frac{x^2-2x-1}{(x-1)^2}$ при $x\ne1$. Проверка через деление: $f=x+1+2/(x-1)$, поэтому $f'=1-2/(x-1)^2$.

Перед differentiation иногда выгодно раскрыть произведение или разделить polynomial. Для second derivative дифференцируй уже упрощённую первую. Не теряй ограничения исходной function при сокращении дробей.

# 3.4 | The Derivative as a Rate of Change
Position · velocity · speed · acceleration · marginal analysis

## Motion Along a Line
При координате $s(t)$ скорость $v=s'$, acceleration $a=v'=s''$, speed $|v|$. Смещение между моментами равно разности координат, distance traveled учитывает каждую часть движения без знака.

Тело движется в положительном направлении при $v>0$ и в отрицательном при $v<0$. Модуль скорости растёт там, где v и a одного знака, и убывает при разных знаках. Одно условие $a>0$ не означает, что тело ускоряется по модулю.

## Rest and Changes of Direction
Реши $v(t)=0$ и проверь знак скорости слева и справа. Остановка без смены знака не является разворотом. При подсчёте пути разбей временной отрезок по нулям v и сложи абсолютные изменения s на полученных интервалах.

Для $s=t^3-3t$ имеем $v=3t^2-3$, $a=6t$. На $0<t<1$ скорость отрицательна, acceleration положительно: тело замедляется; при $t>1$ оба положительны — ускоряется.

## Other Applications
Если C(q) — стоимость выпуска q единиц, предельная стоимость $C'(q)$ приближает добавочную стоимость ещё одной единицы: $C(q+1)-C(q)\approx C'(q)$. Аналогично определяются предельные доход и прибыль. Это приближение локально и требует согласованных единиц.

Темп роста населения $P'(t)$ измеряется в особях на время. Relative rate $P'(t)/P(t)$ — доля на время, а percentage rate в сто раз больше. По условию задачи различай абсолютную rate of change величины и относительную.

# 3.5 | Derivatives of Trigonometric Functions
Trigonometric derivatives · radians · periodic motion

## Six Basic Trigonometric Derivatives
- $(\sin x)'=\cos x$, $(\cos x)'=-\sin x$.
- $(\tan x)'=\sec^2x$, $(\cot x)'=-\csc^2x$.
- $(\sec x)'=\sec x\tan x$, $(\csc x)'=-\csc x\cot x$.

Все формулы предполагают radian measure и применяются только там, где function определена. Для угла, измеренного числом градусов, появляется множитель $\pi/180$.

## Derivation of the Formulas
Разложи $\sin(x+h)$ по angle-addition formula. В difference quotient возникают $\sin h/h\to1$ и $(\cos h-1)/h\to0$. Это даёт derivative sine; аналогично получается cosine. Остальные формулы следуют из частного и обратной величины.

## Products, Quotients, and Higher-Order Derivatives
Для $y=x\sin x$ имеем $y'=\sin x+x\cos x$, $y''=2\cos x-x\sin x$. У sine и cosine derivative повторяются циклом из четырёх шагов. Для $\tan x$ не заменяй derivative на $1/\cos x$: требуется квадрат.

Преобразования тождествами полезны для проверки: например, $1+\tan^2x=\sec^2x$. Но эквивалентные формулы должны рассматриваться на общей domain.

## Oscillatory Motion
Для $s(t)=A\cos(\omega t+\varphi)$ Chain Rule даёт $v=-A\omega\sin(\omega t+\varphi)$ и $a=-\omega^2s$. Amplitude скорости $|A\omega|$, период $2\pi/|\omega|$ при ненулевой частоте. В следующих задачах множитель от внутреннего аргумента обязателен.

# 3.6 | The Chain Rule
Chain rule · composite functions · generalized power rule

## Chain Rule: Statement and Hypotheses
Если g differentiable в x и f differentiable в $g(x)$, то $(f\circ g)'(x)=f'(g(x))g'(x)$. В записи Leibniz $dy/dx=(dy/du)(du/dx)$. Это формула для derivative, а не разрешение сокращать произвольные символы.

Интуиция доказательства: $\Delta y=f'(u)\Delta u+o(\Delta u)$, $\Delta u=g'(x)\Delta x+o(\Delta x)$; подстановка даёт главный член $f'(u)g'(x)\Delta x$. Этот аргумент сохраняется и когда $\Delta u=0$ для некоторых приращений.

## Nested Compositions
Дифференцируй снаружи внутрь и умножай derivative всех слоёв. Для $y=\sin((3x^2+1)^5)$ получаем $y'=\cos((3x^2+1)^5)\cdot5(3x^2+1)^4\cdot6x$.

Generalized Power Rule: $(u^r)'=ru^{r-1}u'$ на области differentiability. Формулы: $(\sin u)'=\cos u\,u'$, $(\cos u)'=-\sin u\,u'$, $(\tan u)'=\sec^2u\,u'$.

## Second Derivative of a Composite Function
Применяй также Product Rule: $[f(g(x))]''=f''(g(x))(g'(x))^2+f'(g(x))g''(x)$. Частая ошибка — потерять второй член или квадрат first derivative g.

Для $y=\sqrt{1+x^2}$: $y'=x/\sqrt{1+x^2}$, $y''=(1+x^2)^{-3/2}$. Проверяй область: формальное отрицательное значение под корнем не задаёт вещественной function.

# 3.7 | Implicit Differentiation
Implicit function · tangent · normal · rational powers

## Implicit Differentiation: Method
Если curve задана $F(x,y)=0$ и локально $y=y(x)$, дифференцируй обе стороны по x, считая y function x. Каждый derivative член от y получает множитель $y'$. Затем собери все y' и реши линейное уравнение относительно него.

В точке, где применима локальная differentiable ветвь и $F_y\ne0$, имеем $y'=-F_x/F_y$. Формула предполагает ненулевой знаменатель; если он нулевой, геометрию точки исследуют отдельно.

## Worked Example: A Circle
Из $x^2+y^2=25$ следует $2x+2yy'=0$, то есть $y'=-x/y$ при $y\ne0$. В точке (3,4) slope −3/4 и tangent line $y-4=-3(x-3)/4$. При $y=0$ окружность имеет vertical tangent, хотя формула для конечной derivative не работает.

## Second Derivatives and Rational Powers
Дифференцируй уравнение, уже содержащее y', ещё раз, используя Product Rule. Для окружности $2+2(y')^2+2yy''=0$, откуда $y''=-[1+(y')^2]/y=-25/y^3$.

Для рациональной степени $y=x^{p/q}$ можно сначала возвести в целую степень, затем дифференцировать неявно. Итоговое правило $px^{p/q-1}/q$ применяется лишь в точках, где исходная вещественная function differentiable. В нуле отрицательные или дробные показатели требуют отдельной проверки.

# 3.8 | Related Rates
Related rates · geometry · differentiation with respect to time

## Related Rates: Five-Step Strategy
Назначь переменные величинам, которые меняются со временем, и нарисуй схему. Запиши геометрическую или физическую связь. Дифференцируй её по t. После этого подставь значения в нужный момент, вырази неизвестную скорость и проверь знак с единицами.

Нельзя заменять меняющуюся переменную её мгновенным числом до differentiation: это уничтожает её derivative. Постоянные размеры, например длина лестницы, действительно имеют нулевую derivative.

## Standard Geometric Relations
Для прямоугольного треугольника $x^2+y^2=s^2$ получаем $xx'+yy'=ss'$. Для шара $V=4\pi r^3/3$ имеем $V'=4\pi r^2r'$. Для конуса $V=\pi r^2h/3$ радиус и высота могут меняться одновременно; если сосуд фиксированной формы, используй подобие, чтобы связать r с h.

Для наблюдателя на фиксированном расстоянии d от вертикального запуска: $s^2=d^2+h^2$, поэтому $s'=hh'/s$. Для угла $\tan\theta=h/d$ имеем $\sec^2\theta\,\theta'=h'/d$.

## Worked Example and Sign Conventions
Лестница длиной 5 м: $x^2+y^2=25$. Если низ удаляется со скоростью $x'=2$ м/с и $x=3$, то $y=4$, $y'=-xx'/y=-3/2$ м/с. Минус означает движение верхнего конца вниз.

В задачах с расстоянием различай rate of change расстояния и модуль скорости объекта. Убывающая площадь имеет отрицательную derivative даже при положительных длинах.

# 3.9 | Linearization and Differentials
Linearization · differential · error estimates · relative error

## Linearization
Linearization в точке a: $L(x)=f(a)+f'(a)(x-a)$. Для differentiable f точная запись $f(a+h)=f(a)+f'(a)h+o(h)$. Ошибка, делённая на h, стремится к нулю; это не утверждение о точном совпадении вне a.

Выбирай a рядом с нужным x, где function и derivative легко вычислить. Например, $\sqrt{4.1}\approx2+(1/4)0.1=2.025$. При положительной second derivative tangent line локально ниже concave up curve; при отрицательной — выше, если соответствующий знак сохраняется на промежутке.

## Differentials and Increments
Назначь независимому приращению $dx=\Delta x$. Тогда $dy=f'(x)dx$, но $\Delta y=f(x+\Delta x)-f(x)$ вообще не равно dy. Для $y=x^2$: $\Delta y=2x\Delta x+(\Delta x)^2$, $dy=2x\Delta x$.

Differential форма Chain Rule: $dy=f'(u)du$, $du=g'(x)dx$. Она согласуется с derivative composition и широко используется при substitution в integral.

## Error Estimation
При небольшой ошибке входа $|\Delta x|\le\varepsilon$ приближённая absolute error выхода $|\Delta y|\approx|f'(x)|\varepsilon$. Relative error приблизительно $|dy/y|$, процентная — $100|dy/y|\%$ при ненулевом y.

Для объёма куба $V=s^3$: $dV=3s^2ds$, $dV/V=3ds/s$. При $s=8.1$ м и $|ds|=0.01$ м получаем $|dV|\approx1.9683$ м³. Это differential оценка, не точная гарантированная граница; точную находят по $(s\pm\varepsilon)^3$.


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

