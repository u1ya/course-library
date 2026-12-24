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
