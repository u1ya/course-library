# Week 01 · Linear Systems and Matrices
Linear equation · equivalent systems · augmented matrix · Gaussian elimination · REF · RREF · consistency · free variables.

## 1. Linear equations and solution sets
**Linear equation** in n variables имеет вид $a_1x_1+\cdots+a_nx_n=b$, где коэффициенты и правая часть фиксированы. Переменные входят только в первой степени, без произведений друг с другом. Например, $2x-y+3z=7$ линейно, а $xy=1$ и $x^2+y=0$ — нет.

**Linear system** из m уравнений с n неизвестными записывается $Ax=b$, где $A\in\mathbb R^{m\times n}$ — **coefficient matrix**, $x\in\mathbb R^n$ — **unknown vector**, $b\in\mathbb R^m$ — **right-hand side**. **Solution set** содержит все x, одновременно удовлетворяющие каждому уравнению.

При $m>n$ система **overdetermined**, при $m<n$ — **underdetermined**. По одному сравнению m и n нельзя определить совместность. Даже overdetermined system может иметь единственное решение или бесконечно много решений.

## 2. Geometric interpretation and number of solutions
В $\mathbb R^2$ каждое невырожденное уравнение задаёт прямую. Две прямые пересекаются в одной точке, совпадают или параллельны без пересечения. В $\mathbb R^3$ уравнение с ненулевым вектором коэффициентов задаёт плоскость.

Над $\mathbb R$ linear system имеет 0, 1 или infinitely many solutions. Если есть разные решения u и v, то для любого t вектор $(1-t)u+tv$ тоже решение. Поэтому ровно двух или трёх решений быть не может.

Уравнение $0=0$ не накладывает ограничений, а $0=c$ при $c\ne0$ делает всю систему несовместной.

## 3. Equivalent systems and elementary row operations
**Equivalent systems** имеют одинаковые solution sets. Число уравнений у них может различаться.

Три **elementary row operations**, сокращённо ERO, сохраняют решения расширенной системы.

- **Row interchange** — $R_i\leftrightarrow R_j$.
- **Row scaling** — $R_i\gets cR_i$, где $c\ne0$.
- **Row replacement** — $R_i\gets R_i+cR_j$, где $i\ne j$.

Каждая операция обратима. Именно обратимость гарантирует, что решения сохраняются в обе стороны. Умножение строки на ноль обратимости не имеет.

**Augmented matrix** — $[A\mid b]$. Все операции нужно выполнять над всей строкой, включая b. Матрицы **row equivalent**, если одна получается из другой последовательностью ERO. Row equivalence расширенных матриц влечёт equivalence систем. Обратное утверждение в общем случае неверно, например для двух несовместных систем одинакового размера их пустые solution sets совпадают, а RREF могут различаться.

## 4. Row echelon form and reduced row echelon form
**Leading entry** — первый ненулевой элемент строки. Матрица находится в **row echelon form**, REF, если все нулевые строки стоят снизу, ведущий элемент каждой следующей ненулевой строки расположен правее предыдущего, а под каждым ведущим элементом стоят нули.

Для **reduced row echelon form**, RREF, дополнительно каждый leading entry равен 1 и является единственным ненулевым элементом своего столбца. Такой элемент называют **pivot**. В computational context слово pivot также используют для ведущего ненулевого элемента до нормировки.

REF обычно не единственна. RREF каждой матрицы единственна. Ненулевые элементы над pivots допустимы в REF, но должны исчезнуть в RREF.

## 5. Gaussian and Gauss–Jordan elimination
**Gaussian elimination** выполняет forward elimination до REF. Двигайся слева направо, выбирай ненулевой pivot, при необходимости меняй строки местами и исключай элементы под ним. Если в текущем столбце ниже уже выбранных pivots стоят только нули, переходи к следующему столбцу.

**Back substitution** решает систему из REF снизу вверх. Для RREF используй **Gauss–Jordan elimination** — нормируй pivots и исключай элементы над ними, двигаясь от последнего pivot к первому.

Не обязательно сразу делить каждую строку на pivot. Иногда сохранение целых чисел упрощает арифметику. При параметре a деление на выражение с a разрешено только в ветви, где оно ненулевое.

## 6. Consistent and inconsistent systems
**Consistent** означает хотя бы одно решение. **Inconsistent** означает отсутствие решений.

После row reduction система несовместна ровно тогда, когда возникает строка $[0\ \cdots\ 0\mid c]$ с $c\ne0$. Эквивалентно, последний столбец augmented matrix содержит pivot.

Для совместной системы неизвестные в pivot columns — **basic variables**, остальные — **free variables**. При n неизвестных и r pivots в coefficient matrix число свободных переменных равно $n-r$.

- Нет free variables и нет противоречивой строки — unique solution.
- Есть free variables и нет противоречивой строки — infinitely many solutions.
- Есть противоречивая строка — no solution независимо от остальных строк.

Позднее это выражается **rank criterion** — $\operatorname{rank}A=\operatorname{rank}[A\mid b]$. Не путай число pivots A с числом pivots augmented matrix.

## 7. Worked example — parametric solution
Пусть RREF расширенной матрицы равна $\begin{pmatrix}1&0&2&\mid&3\\0&1&-1&\mid&2\\0&0&0&\mid&0\end{pmatrix}$.

Pivot columns — 1 и 2. Выбери $x_3=t$. Тогда $x_1=3-2t$, $x_2=2+t$.

**Parametric vector form** имеет вид $x=(3,2,0)^T+t(-2,1,1)^T$. Это прямая в $\mathbb R^3$. Подстановка в приведённую систему проверяет обе строки для любого t.

Если вместо последней строки стоит $[0\ 0\ 0\mid1]$, свободный параметр уже не даёт решения, потому что система содержит противоречие.

## 8. Worked example — a parameter case split
Рассмотри $x+y=1$, $2x+ay=b$. Операция $R_2\gets R_2-2R_1$ даёт $(a-2)y=b-2$.

- Если $a\ne2$, получаем $y=(b-2)/(a-2)$, $x=1-y$. Решение единственное.
- Если $a=2$ и $b=2$, вторая строка нулевая, поэтому $y=t$, $x=1-t$.
- Если $a=2$ и $b\ne2$, возникает $0=b-2$, поэтому решений нет.

В задачах с параметрами сначала выделяй значения, при которых исчезает будущий pivot. Иначе деление уничтожит важную ветвь.

## 9. Homogeneous systems
**Homogeneous system** имеет вид $Ax=0$. Вектор $x=0$ — **trivial solution**, поэтому система всегда consistent. Любое ненулевое решение — **nontrivial solution**.

У homogeneous system nontrivial solutions существуют ровно тогда, когда есть free variables. В частности, если $n>m$, то r не превышает m, поэтому $n-r>0$ и решений бесконечно много.

Solution set однородной системы проходит через начало координат. Solution set совместной неоднородной системы — сдвиг этого множества, что подробно разбирается в Week 04.

## 10. Exam checklist
Умей различать REF и RREF, находить basic/free variables, записывать все ветви по параметру и давать полную parametric vector form. Проверяй решение подстановкой в исходные уравнения.

**Common mistakes** — менять только A без b, считать любую нулевую строку противоречием, делить на потенциально нулевой параметр, делать вывод о решениях только из числа уравнений.

# Week 02 · Matrix Algebra
Matrix operations · matrix-vector product · matrix multiplication · block matrices · transpose · outer product.

## 1. Shape, equality and entrywise operations
Для $A=(a_{ij})\in\mathbb R^{m\times n}$ индекс i обозначает row, индекс j — column. Матрица **square**, если $m=n$, **tall**, если $m>n$, и **wide**, если $m<n$.

Равенство $A=B$ требует одинакового shape и $a_{ij}=b_{ij}$ для всех индексов. Сложение и scalar multiplication выполняются поэлементно. Сумма определена только для одинаковых размеров.

**Zero matrix** обозначается 0 с нужным размером. **Identity matrix** $I_n$ имеет единицы на диагонали и нули вне неё. При допустимых размерах $I_mA=A=AI_n$.

## 2. Matrix-vector multiplication
Если столбцы A равны $a_1,\ldots,a_n$, то $Ax=x_1a_1+\cdots+x_na_n$.

Это **column interpretation**. **Row interpretation** даёт $(Ax)_i=\sum_{j=1}^na_{ij}x_j$. В первом представлении Ax — linear combination столбцов, во втором каждая выходная координата получается как row-by-column product.

Например, для $A=\begin{pmatrix}1&2&-1\\0&3&4\end{pmatrix}$ и $x=(2,-1,1)^T$ имеем $Ax=(-1,1)^T$. По столбцам это $2(1,0)^T-(2,3)^T+(-1,4)^T$.

Линейность умножения означает $A(\alpha x+\beta y)=\alpha Ax+\beta Ay$.

## 3. Matrix multiplication
Если $A\in\mathbb R^{m\times n}$ и $B\in\mathbb R^{n\times p}$, то $AB\in\mathbb R^{m\times p}$ и $(AB)_{ij}=\sum_{k=1}^na_{ik}b_{kj}$.

Внутренние размеры должны совпадать, внешние определяют результат. Столбцы AB равны $Ab_1,\ldots,Ab_p$, где $b_j$ — столбцы B.

**Associativity** даёт $(AB)C=A(BC)$, поэтому в $ABCx$ можно сначала вычислить Cx. **Distributivity** даёт $A(B+C)=AB+AC$ и $(A+B)C=AC+BC$. Порядок множителей сохраняется.

## 4. Noncommutativity and cancellation
В общем случае **matrix multiplication is not commutative**. Для $A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$ и $B=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ имеем $AB=\begin{pmatrix}0&1\\2&0\end{pmatrix}$, а $BA=\begin{pmatrix}0&2\\1&0\end{pmatrix}$.

Из $AB=0$ не следует $A=0$ или $B=0$. Например, $\operatorname{diag}(1,0)\operatorname{diag}(0,1)=0$.

Из $AB=AC$ нельзя сокращать A без дополнительного условия. Если A имеет trivial null space, то из $A(B-C)=0$ следует $B=C$. В частности, это верно для invertible A.

Формула $(A+B)^2=A^2+AB+BA+B^2$. Заменять два средних слагаемых на 2AB можно, если $AB=BA$.

## 5. Powers and diagonal matrices
Для square matrix $A^0=I$, $A^{k+1}=A^kA$. Законы $A^rA^s=A^{r+s}$ и $(A^r)^s=A^{rs}$ относятся к степеням одной матрицы. Формула $(AB)^k=A^kB^k$ в общем случае неверна.

**Diagonal matrix** $D=\operatorname{diag}(d_1,\ldots,d_n)$ имеет нули вне диагонали. $DA$ масштабирует row i на $d_i$, а $AD$ масштабирует column j на $d_j$. Для diagonal D её степени вычисляются по диагонали.

**Upper triangular** означает $a_{ij}=0$ при $i>j$, **lower triangular** — при $i<j$. Произведение двух upper triangular matrices остаётся upper triangular. Аналогично для lower triangular matrices.

## 6. Transpose
**Transpose** $A^T$ меняет строки и столбцы местами, $(A^T)_{ij}=a_{ji}$. Shape меняется с $m\times n$ на $n\times m$.

Основные правила — $(A^T)^T=A$, $(A+B)^T=A^T+B^T$, $(cA)^T=cA^T$, $(AB)^T=B^TA^T$.

Последняя формула меняет порядок. Проверка через entries даёт $(AB)_{ji}=\sum_ka_{jk}b_{ki}=(B^TA^T)_{ij}$. Для трёх множителей $(ABC)^T=C^TB^TA^T$.

## 7. Symmetric and skew-symmetric matrices
**Symmetric matrix** удовлетворяет $A^T=A$. **Skew-symmetric matrix** удовлетворяет $A^T=-A$. Для real skew-symmetric matrix все diagonal entries равны нулю.

Для любой real square matrix существует единственное разложение $A=S+K$, где $S=(A+A^T)/2$ symmetric, а $K=(A-A^T)/2$ skew-symmetric.

Матрицы $A^TA$ и $AA^T$ symmetric, даже если A rectangular. Позднее положительность $x^TA^TAx=\|Ax\|^2$ поможет доказать rank identities и построить SVD.

## 8. Partitioned matrices and block multiplication
**Partitioned matrix** разбита на **blocks**. Блоки можно складывать и умножать как entries, если все необходимые размеры совместимы. Скаляры внутри блоков заменяются матрицами, поэтому порядок важен.

Для $A=\begin{pmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{pmatrix}$ и совместимой B верхний левый блок AB равен $A_{11}B_{11}+A_{12}B_{21}$. Верхний правый блок равен $A_{11}B_{12}+A_{12}B_{22}$.

Например, $\begin{pmatrix}I&B\\0&I\end{pmatrix}\begin{pmatrix}I&C\\0&I\end{pmatrix}=\begin{pmatrix}I&B+C\\0&I\end{pmatrix}$. Это удобно для block inverses и elementary operations.

У **block diagonal matrix** операции выполняются отдельно на диагональных блоках. Её обратная существует ровно тогда, когда каждый diagonal block обратим.

## 9. Outer products and column-row expansion
Для column vectors $u\in\mathbb R^m$ и $v\in\mathbb R^n$ **outer product** $uv^T$ — матрица размера $m\times n$, $(uv^T)_{ij}=u_iv_j$.

Если оба вектора ненулевые, все столбцы — multiples of u, и хотя бы один ненулевой, поэтому rank равен 1. Если один вектор нулевой, rank равен 0.

Если $A=[a_1\ \cdots\ a_n]$, а строки B равны $r_1^T,\ldots,r_n^T$, то $AB=\sum_{k=1}^na_kr_k^T$. Это **column-row expansion**. Не путай outer product с inner product $u^Tv$, который даёт скаляр при одинаковой длине векторов.

## 10. Exam checklist
Перед вычислением выпиши размеры. Проверяй один entry результата другим способом. При transpose и inverse меняй порядок множителей.

Для доказательства matrix identity можно сравнить entries, действие обеих частей на произвольный x или блоки. Из равенства действия на каждый standard basis vector следует равенство матриц.

# Week 03 · Matrix Inverses, Elementary Matrices and LU
Invertibility · elementary matrices · permutation matrices · Gaussian factorization · LU · PLU · LDU.

## 1. Inverse and nonsingularity
Для $A\in\mathbb R^{n\times n}$ матрица B является **inverse**, если $AB=BA=I_n$. Обозначение $B=A^{-1}$. Матрица **invertible**, или **nonsingular**, если такая B существует, иначе **singular**.

Inverse unique. Если B и C обе обратные, то $B=B(AC)=(BA)C=C$.

Для square A и B достаточно проверить одну сторону $AB=I$, поскольку тогда обе матрицы имеют full rank, а значит обратимы. Для rectangular matrices одно произведение может быть identity без identity в другом порядке.

## 2. Rules for inverses
При существовании всех обратных выполняются $(A^{-1})^{-1}=A$, $(A^T)^{-1}=(A^{-1})^T$, $(AB)^{-1}=B^{-1}A^{-1}$ и $(cA)^{-1}=c^{-1}A^{-1}$ при $c\ne0$.

Проверка product rule — $(AB)(B^{-1}A^{-1})=I$ и $(B^{-1}A^{-1})(AB)=I$. Порядок меняется, потому что обратные должны встретиться с исходными соседними множителями.

Для 2×2 matrix $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ имеем $A^{-1}=(ad-bc)^{-1}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$ при $ad-bc\ne0$.

Общей формулы $(A+B)^{-1}=A^{-1}+B^{-1}$ нет. В matrix equation различай left multiplication и right multiplication. Из $AX=B$ следует $X=A^{-1}B$, из $XA=B$ следует $X=BA^{-1}$.

## 3. Elementary matrices and multiplication order
**Elementary matrix** получается одной ERO из identity. Умножение EA слева выполняет над A ту же row operation. Умножение справа выполняет соответствующую column operation.

Inverse elementary matrix соответствует обратной операции. Row swap обратен себе. Row scaling c отменяется scaling $1/c$. Row replacement с c отменяется replacement с $-c$.

Если операции выполнялись в порядке $E_1,E_2,\ldots,E_k$, итоговая матрица равна $E_k\cdots E_2E_1A$. Самая первая операция стоит ближе к A.

Если $E_k\cdots E_1A=I$, то $A^{-1}=E_k\cdots E_1$, а $A=E_1^{-1}\cdots E_k^{-1}$. Обе factorization formulas полезны в Assignments.

## 4. Invertible Matrix Theorem
Для square $n\times n$ matrix A следующие условия equivalent.

- A invertible.
- RREF(A) равна $I_n$, то есть pivot есть в каждом row и column.
- $Ax=0$ имеет только trivial solution.
- Columns of A linearly independent.
- Columns of A form a basis of $\mathbb R^n$.
- $Ax=b$ имеет unique solution для каждого $b\in\mathbb R^n$.
- $\operatorname{rank}A=n$, nullity равна 0.
- $\det A\ne0$, а 0 не является eigenvalue.

Часть терминов вводится позднее, но это одна цепочка равносильных критериев. Для rectangular matrices независимость столбцов и spanning всей target space уже не равносильны.

## 5. Computing the inverse by row reduction
Построй $[A\mid I]$ и выполни ERO до identity слева. Результат справа равен $A^{-1}$, потому что на обе части действовало одно произведение elementary matrices.

Если A singular, identity слева получить нельзя. Для $A=\begin{pmatrix}1&2\\0&2\end{pmatrix}$ сначала раздели вторую строку на 2, затем вычти её удвоенную из первой. Получишь $A^{-1}=\begin{pmatrix}1&-1\\0&1/2\end{pmatrix}$.

Чтобы решить одну систему, elimination обычно короче вычисления inverse. Для многих right-hand sides удобно один раз получить factorization A.

## 6. Permutation matrices
**Permutation matrix** P получается перестановкой строк identity. В каждом row и column ровно одна единица. PA переставляет rows of A, AP переставляет columns.

Всегда $P^{-1}=P^T$. Одна row swap matrix symmetric, но произведение нескольких swaps может не быть symmetric. Если $PA=LU$, то исходная матрица $A=P^TLU$.

При решении $Ax=b$ перестановку нужно применить и к b, получив $LUx=Pb$.

## 7. LU decomposition and elimination multipliers
В стандартной нормировке **LU decomposition** означает $A=LU$, где L **unit lower triangular**, то есть lower triangular с diagonal entries 1, а U upper triangular.

При Gaussian elimination операция $R_i\gets R_i-m_{ij}R_j$ использует **multiplier** $m_{ij}=a_{ij}^{\mathrm{current}}/a_{jj}^{\mathrm{current}}$. Этот m записывается в $L_{ij}$, а не с противоположным знаком.

Если elimination проходит без row swaps и все нужные pivots ненулевые, LU строится непосредственно. Для nonsingular A существование стандартного LU без swaps эквивалентно ненулевым leading principal minors.

## 8. Worked example — LU and solving a system
Пусть $A=\begin{pmatrix}2&1\\4&5\end{pmatrix}$ и $b=(5,17)^T$. Multiplier $m_{21}=2$, поэтому $L=\begin{pmatrix}1&0\\2&1\end{pmatrix}$, $U=\begin{pmatrix}2&1\\0&3\end{pmatrix}$.

Проверь $LU=A$. Затем **forward substitution** решает $Ly=b$. Получаем $y_1=5$, $2y_1+y_2=17$, значит $y_2=7$.

**Back substitution** решает $Ux=y$. Получаем $x_2=7/3$, $x_1=(5-7/3)/2=4/3$. Подстановка даёт $Ax=(5,17)^T$.

Важно различать вспомогательный y и искомый x. При нескольких b те же L и U используются повторно.

## 9. PLU and LDU decompositions
Если pivot нулевой, может понадобиться row interchange. Тогда стандартная запись — $PA=LU$, часто называемая **PLU decomposition**.

Пример $A=\begin{pmatrix}0&1\\2&3\end{pmatrix}$. Перестановка двух строк даёт $PA=\begin{pmatrix}2&3\\0&1\end{pmatrix}$, поэтому можно взять $L=I$, $U=PA$.

В 3×3 и больше при поздней перестановке rows нужно переставить и ранее вычисленные элементы соответствующих rows L в уже заполненных columns. Оставлять L неизменной нельзя.

Если U имеет ненулевую диагональ, выдели $D=\operatorname{diag}(u_{11},\ldots,u_{nn})$ и $\widehat U=D^{-1}U$. Тогда $PA=LD\widehat U$, где обе triangular factors L и $\widehat U$ имеют единицы на диагонали. Это **LDU decomposition** после permutation.

## 10. Proof patterns and common mistakes
Из nonzero diagonal у triangular A следует invertibility. Inverse upper triangular matrix также upper triangular, что можно доказать решением $Ax=e_j$ по столбцам.

Для square A и B произведение AB invertible ровно тогда, когда обе матрицы invertible. Но singular factorization и rectangular one-sided inverses требуют отдельных рассуждений.

В задачах на ERO проверь порядок elementary factors. В LU не нормируй U rows без учёта изменения L или D. Финальная проверка $PA=LU$ быстро обнаруживает неверные знаки и перестановки.

# Week 04 · Vectors, Linear Combinations and Linear Independence
Euclidean vectors · parametric vector form · span · spanning sets · linear dependence.

## 1. Vectors and operations
В $\mathbb R^n$ vector — ordered n-tuple, обычно column vector. Сложение и scalar multiplication выполняются покоординатно. Вектор $u-v$ означает $u+(-1)v$.

**Linear combination** векторов $v_1,\ldots,v_k$ — выражение $c_1v_1+\cdots+c_kv_k$ со скалярами из выбранного поля. Коэффициенты могут быть нулевыми, отрицательными или дробными.

В геометрических задачах vector может обозначать направление или position vector точки. Прямая через p в направлении v записывается $p+tv$. При $p\ne0$ такая прямая обычно не является vector subspace.

## 2. Span and spanning sets
**Span** — множество всех linear combinations, $\operatorname{span}(v_1,\ldots,v_k)=\{\sum_ic_iv_i\}$.

Один nonzero vector порождает line through the origin. Два независимых вектора в $\mathbb R^3$ порождают plane through the origin. Если один из них кратен другому, span остаётся прямой.

Набор является **spanning set of V**, если его span равен V. Spanning set может содержать лишние векторы. Нулевая linear combination показывает, что любой span содержит zero vector.

## 3. Membership in a span
Чтобы решить, лежит ли $b$ в span данных vectors, поставь их столбцами $A=[v_1\ \cdots\ v_k]$ и реши $Ac=b$.

Если система consistent, её решения дают коэффициенты linear combination. Если inconsistent, b не лежит в span. Не следует сравнивать по отдельности только одну или две координаты, нужно выполнить все координатные условия.

Пример $v_1=(1,2,0)^T$, $v_2=(0,1,1)^T$. Уравнение $av_1+bv_2=(3,8,2)^T$ требует $a=3$, $b=2$ и $2a+b=8$. Все условия выполнены. Для $(3,9,2)^T$ третья и первая координаты задают те же a и b, но средняя уже не совпадает.

## 4. Linear independence
Vectors $v_1,\ldots,v_k$ **linearly independent**, LI, если из $\sum_ic_iv_i=0$ следует $c_1=\cdots=c_k=0$. Иначе они **linearly dependent**, LD.

Проверка выполняется через homogeneous system $Ac=0$. Только trivial solution означает LI. Наличие free variable означает LD.

Один vector LI ровно тогда, когда он nonzero. Набор с zero vector всегда LD. Два nonzero vectors LD ровно тогда, когда один scalar multiple другого. Для трёх и более vectors отсутствие попарной кратности ещё не гарантирует LI.

## 5. Dependence relations and redundant vectors
Если набор LD, то существует **nontrivial dependence relation** $\sum_ic_iv_i=0$. Выбери индекс j с $c_j\ne0$ и вырази $v_j=-\sum_{i\ne j}(c_i/c_j)v_i$.

Поэтому удаление такого $v_j$ не меняет span. Обратно, если vector лежит в span остальных, набор LD.

Например, $(1,0),(0,1),(1,1)$ попарно не кратны, но $v_1+v_2-v_3=0$. Третий vector redundant. Удаление любого vector, для которого коэффициент в relation ненулевой, сохраняет span.

## 6. Dimension bounds before formal dimension theory
Более n vectors в $\mathbb R^n$ обязательно LD, потому что соответствующая matrix имеет больше columns, чем rows, и homogeneous system имеет free variable.

Если k vectors spanning $\mathbb R^n$, то $k\ge n$. Если k vectors LI в $\mathbb R^n$, то $k\le n$.

Добавление нового vector к LI set сохраняет LI ровно тогда, когда новый vector не лежит в старом span. Добавление vector из старого span не расширяет span.

## 7. Homogeneous solution sets and directions
Реши $Ax=0$ в RREF. Для каждой free variable создай vector, присвоив ей 1, остальным free variables 0. Basic variables вычисляй из строк системы.

Пример $x_1+3x_3-2x_4=0$, $x_2+x_3-3x_4=0$. Пусть $x_3=s$, $x_4=t$. Тогда $x=s(-3,-1,1,0)^T+t(2,3,0,1)^T$.

Эти direction vectors LI, потому что в free positions их координаты образуют identity. Они порождают всё homogeneous solution set.

## 8. General solution of a nonhomogeneous system
Если $x_p$ — **particular solution** системы $Ax=b$, то все решения имеют вид $x=x_p+x_h$, где $Ax_h=0$.

Доказательство в обе стороны. Если $Ax_h=0$, то $A(x_p+x_h)=b$. Если Ax=b, то $A(x-x_p)=0$, значит разность лежит в homogeneous solution set.

При предыдущих левых частях и правых частях 4 и 0 можно взять $x_p=(4,0,0,0)^T$. Тогда $x=(4,0,0,0)^T+s(-3,-1,1,0)^T+t(2,3,0,1)^T$.

Выбор particular solution не единственен, но множество всех решений от него не зависит. Nonhomogeneous solution set обычно affine, поэтому не замкнуто относительно сложения.

## 9. Worked example — independence with a parameter
Пусть $v_1=(1,2,0)^T$, $v_2=(0,1,1)^T$, $v_3=(2,k,3)^T$.

Чтобы зависимость существовала, v3 должен быть linear combination первых двух, поскольку первые два уже LI. Первая координата требует коэффициент 2 при v1, третья — 3 при v2. Средняя получается $2\cdot2+3=7$.

При $k=7$ имеем $v_3=2v_1+3v_2$, поэтому LD. При $k\ne7$ все три vectors LI. Позднее тот же результат даст determinant матрицы столбцов.

## 10. Proof and exam checklist
Для LI proof начинай с произвольной комбинации, равной нулю, и выводи нулевые coefficients. Для LD достаточно одной nontrivial relation. Для равенства spans покажи включение в каждую сторону, выразив generators одного через другой.

**Common mistakes** — проверять LI через $Ac=b$ с ненулевой b, путать vectors с coefficients, объявлять три попарно некратных vectors LI, забывать particular solution в неоднородной системе.

# Week 05 · Vector Spaces, Subspaces, Basis and Coordinates
Vector space axioms · unusual operations · subspace test · basis theorem · dimension · coordinate vector.

## 1. Vector spaces over a field
**Vector space over $\mathbb F$** состоит из множества V с операциями vector addition и scalar multiplication, удовлетворяющими аксиомам. В курсе основное поле $\mathbb R$, а в complex topics — $\mathbb C$.

Сначала проверяется **closure** — $u+v\in V$ и $cu\in V$. Затем для всех подходящих vectors и scalars нужны следующие свойства.

- $u+v=v+u$ — commutativity of addition.
- $(u+v)+w=u+(v+w)$ — associativity of addition.
- Существует zero vector $0_V$, для которого $u+0_V=u$.
- Для каждого u есть additive inverse $-u$, и $u+(-u)=0_V$.
- $a(bu)=(ab)u$ — compatibility of scalar multiplication.
- $a(u+v)=au+av$ — distributivity over vector addition.
- $(a+b)u=au+bu$ — distributivity over scalar addition.
- $1u=u$ — scalar identity.

В некоторых изложениях closure считают отдельными аксиомами и получают десять пунктов. Математическое содержание совпадает.

## 2. Consequences and unusual operations
Zero vector unique. Если 0 и 0′ обе neutral elements, то $0=0+0'=0'$. Additive inverse также unique.

Из distributivity следуют $0u=0_V$, $a0_V=0_V$, $(-1)u=-u$. Например, $0u=(0+0)u=0u+0u$, а прибавление additive inverse даёт $0u=0_V$.

Если заданы unusual operations, символ zero не обязан обозначать обычное число 0. Пример из lecture notes — $V=\mathbb R_{>0}$ с $u\oplus v=uv$ и $a\odot u=u^a$. Здесь zero vector равен 1, additive inverse u равен $1/u$, а отображение $\log u$ переводит операции в обычные addition и scalar multiplication на $\mathbb R$.

Для такого V нельзя проверять closure относительно обычного сложения, потому что операция уже переопределена.

## 3. Standard examples
$\mathbb R^n$, $\mathbb C^n$, пространство всех $m\times n$ matrices, $P_n$ и $C[a,b]$ являются vector spaces с обычными покоординатными или поточечными операциями.

$P_n$ означает polynomials of degree at most n. В него входят zero polynomial и constants. Множество polynomials of degree exactly n vector space не образует, потому что leading terms могут сократиться, а zero polynomial туда не входит.

$C[a,b]$ — continuous real functions на всём отрезке. Сумма continuous functions и scalar multiple continuous function остаются continuous.

## 4. Subspace test
Непустое $W\subseteq V$ — **subspace**, если операции унаследованы от V и W closed under addition and scalar multiplication.

Удобная equivalent form — $0_V\in W$ и $au+bv\in W$ для всех $u,v\in W$ и scalars a,b. Проверка нуля устанавливает nonemptiness. Остальные vector space axioms наследуются от V.

Чтобы доказать subspace, возьми arbitrary u,v из W, запиши их определяющие свойства и проверь linear combination. Для опровержения хватит одного counterexample или отсутствия zero vector.

## 5. Examples and counterexamples of subspaces
$W=\{(x,y,z)\mid x+y-3z=0\}$ — subspace of $\mathbb R^3$. Для u,v из W соответствующее выражение для $au+bv$ равно a·0+b·0.

$W=\{(x,y)\mid x+y=1\}$ не содержит zero vector. Unit circle не closed under scalar multiplication. Первый квадрант с обычными операциями нарушает closure при отрицательных scalars.

Все symmetric matrices образуют subspace, поскольку $(aA+bB)^T=aA+bB$. Skew-symmetric matrices также образуют subspace.

Любой span — subspace, потому что сумма и scalar multiple linear combinations остаются linear combinations.

## 6. Intersections, sums and unions
Intersection $U\cap W$ subspaces всегда subspace. Все defining properties сохраняются одновременно в обоих множествах.

**Sum of subspaces** $U+W=\{u+w\mid u\in U,w\in W\}$ — subspace и наименьшее subspace, содержащее U и W.

Union $U\cup W$ в общем случае subspace не является. Для разных coordinate axes их union не содержит $(1,1)$, хотя содержит $(1,0)$ и $(0,1)$. Union является subspace ровно тогда, когда одно из двух subspaces содержится в другом.

## 7. Basis and the Basis Theorem
**Basis** of V — linearly independent spanning set. Обе части обязательны. Basis обеспечивает unique representation $v=c_1b_1+\cdots+c_nb_n$.

Почему representation unique? Если есть два разложения, их разность даёт $\sum_i(c_i-d_i)b_i=0$. Linear independence вынуждает $c_i=d_i$.

Basis можно описать как spanning set with no redundant vectors или maximal linearly independent set. Здесь maximal означает, что добавить vector из V с сохранением LI уже нельзя.

Все bases конечномерного V имеют одинаковое число vectors. Это число — **dimension**, $\dim V$. В zero space $\{0\}$ basis — empty set, а dimension 0. Сам singleton $\{0\}$ basis не является.

## 8. Constructing and extending a basis
Из finite spanning set удаляй redundant vectors, пока не останется LI set. Из LI set добавляй vectors вне текущего span, пока span не станет равен V.

В n-dimensional V набор из n vectors является basis, если доказана хотя бы одна часть — independence или spanning. Для меньшего или большего числа vectors это сокращение неприменимо.

Если $W\subseteq V$, то $\dim W\le\dim V$. Если размеры конечны и равны, то $W=V$. Для суммы subspaces $\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$.

Идея последней формулы — начать с basis intersection, дополнить его до bases U и W и объединить добавленные vectors без повторного подсчёта общей части.

## 9. Typical dimensions
Для $P_n$ standard basis $(1,x,\ldots,x^n)$ даёт $\dim P_n=n+1$. Для $m\times n$ matrices standard matrix units дают dimension mn.

Для symmetric $n\times n$ matrices свободны n diagonal и $n(n-1)/2$ entries над diagonal. Dimension равна $n(n+1)/2$.

Для skew-symmetric real matrices diagonal нулевая, а entries снизу определяются entries сверху. Dimension равна $n(n-1)/2$.

В $\mathbb C^n$ dimension над $\mathbb C$ равна n, а над $\mathbb R$ — 2n. Поэтому поле scalars нужно указывать.

## 10. Ordered basis and coordinate vector
Для **ordered basis** $B=(b_1,\ldots,b_n)$ координатный vector определяется $[v]_B=(c_1,\ldots,c_n)^T$, где $v=\sum_ic_ib_i$.

Порядок basis vectors важен. Vector v и coordinate vector $[v]_B$ могут выглядеть по-разному и даже принадлежать разным по описанию пространствам. Например, polynomial v лежит в $P_2$, а $[v]_B$ — в $\mathbb R^3$.

Для basis $B=(1+x,1-x)$ и $p=3+x$ реши $p=a(1+x)+b(1-x)$. Сравнение coefficients даёт $a+b=3$, $a-b=1$, значит $[p]_B=(2,1)^T$.

Если V — subspace of $\mathbb R^m$ с basis matrix $B=[b_1\ \cdots\ b_n]$, то $v=B[v]_B$. B может быть rectangular, поэтому формула $B^{-1}v$ применима только к square invertible basis matrix.

## 11. Proof templates and common mistakes
Для basis of polynomial space сравни coefficients одинаковых powers. Для function space используй identities или значения в точках, достаточные для конкретного finite-dimensional span.

В задачах со специально заданными operations отдельно найди zero vector и additive inverse. Для subspace нельзя заменить условие наглядной картинкой. Для basis недостаточно просто посчитать vectors без проверки нужного dimension и LI/spanning.

# Week 06 · Fundamental Spaces, Rank and Change of Basis
Column space · row space · null space · rank-nullity · transition matrix · full rank.

## 1. Four fundamental subspaces
Для $A\in\mathbb R^{m\times n}$ определены следующие spaces.

- **Column space** $\operatorname{Col}(A)=\{Ax\mid x\in\mathbb R^n\}\subseteq\mathbb R^m$.
- **Row space** $\operatorname{Row}(A)=\operatorname{Col}(A^T)\subseteq\mathbb R^n$.
- **Null space** $\operatorname{Null}(A)=\{x\mid Ax=0\}\subseteq\mathbb R^n$.
- **Left null space** $\operatorname{Null}(A^T)\subseteq\mathbb R^m$.

Не смешивай ambient spaces. Column space и left null space состоят из m-component vectors. Row space и null space — из n-component vectors.

Null space subspace, потому что A0=0 и $A(au+bv)=aAu+bAv=0$. Column и row spaces subspaces как spans.

## 2. What row operations preserve
Если $R=EA$, где E invertible, то $\operatorname{Null}(R)=\operatorname{Null}(A)$, потому что $EAx=0$ равносильно $Ax=0$.

Также $\operatorname{Row}(R)=\operatorname{Row}(A)$ — каждая новая row является linear combination старых, а inverse operations дают обратное включение.

Column space в общем случае меняется. При этом dependence relations между columns сохраняются, поскольку $\sum_jc_ja_j=0$ равносильно $\sum_jc_jEa_j=0$.

Поэтому indices pivot columns сохраняют информацию о выборе basis columns исходной A, но сами reduced columns могут порождать другое subspace.

## 3. Algorithms for bases
Для **basis of Col(A)** найди REF или RREF и выпиши pivot column indices. Затем возьми columns с этими indices именно из original A.

Для **basis of Row(A)** возьми все nonzero rows REF или RREF. Эти rows LI благодаря разным leading positions.

Для **basis of Null(A)** реши $Ax=0$ и выпиши direction vectors при free variables. Для **basis of Null($A^T$)** повтори тот же алгоритм для transpose.

Если нужен basis, состоящий из original rows, найди pivot columns of $A^T$ и возьми соответствующие rows original A.

## 4. Rank and nullity
**Rank** равен dimension column space и dimension row space. Равенство column rank и row rank объясняется тем, что оба равны числу pivots.

**Nullity** — dimension null space. **Rank–Nullity Theorem** для $m\times n$ matrix утверждает $\operatorname{rank}A+\operatorname{nullity}A=n$.

Для transpose получаем $\dim\operatorname{Null}(A^T)=m-\operatorname{rank}A$. Всегда $\operatorname{rank}A=\operatorname{rank}A^T\le\min(m,n)$.

**Full column rank** означает rank n. **Full row rank** означает rank m. **Full rank** означает rank $\min(m,n)$, поэтому у rectangular matrix full rank не обязательно означает оба предыдущих свойства.

## 5. Worked example — three bases from one reduction
Пусть $A=\begin{pmatrix}1&2&3\\2&4&6\end{pmatrix}$. RREF равна $\begin{pmatrix}1&2&3\\0&0&0\end{pmatrix}$.

Pivot column только первая. Basis of Col(A) — $\{(1,2)^T\}$. Basis of Row(A) — $\{(1,2,3)\}$. Rank равен 1.

Решение $x_1+2x_2+3x_3=0$ даёт $x=s(-2,1,0)^T+t(-3,0,1)^T$. Эти два vectors образуют basis of Null(A), поэтому nullity 2, и $1+2=3$.

Для left null space реши $y_1+2y_2=0$. Basis — $\{(-2,1)^T\}$, dimension 1, что совпадает с $m-r=2-1$.

## 6. Systems and full rank
$Ax=b$ consistent ровно тогда, когда $b\in\operatorname{Col}(A)$. Для каждого b из $\mathbb R^m$ решение существует ровно при full row rank.

Для каждого consistent right-hand side решение unique ровно при full column rank. Если columns dependent, то к particular solution можно прибавлять nonzero null vectors.

Если $m>n$, full column rank может дать unique solution только для b в column space. Если $m<n$, full row rank даёт решения для всех b, но у каждого решения есть $n-m$ свободных параметров.

## 7. Rank identities useful in assignments
Умножение слева или справа на invertible matrix сохраняет rank. Например, rank(PA)=rank(A) и rank(AQ)=rank(A) при square invertible P,Q подходящих размеров.

$\operatorname{rank}(AB)\le\min(\operatorname{rank}A,\operatorname{rank}B)$, потому что image AB содержится в image A, а factor B ограничивает доступные направления.

$\operatorname{rank}(A+B)\le\operatorname{rank}A+\operatorname{rank}B$. Каждый column суммы лежит в sum of column spaces.

Над $\mathbb R$ выполняется $\operatorname{Null}(A^TA)=\operatorname{Null}(A)$, поскольку $x^TA^TAx=\|Ax\|^2$. Поэтому rank($A^TA$)=rank(A). Над $\mathbb C$ для того же аргумента нужен $A^*A$.

## 8. Change of basis and transition matrix
Пусть B и C — ordered bases одного n-dimensional space V. **Transition matrix** $P_{C\leftarrow B}$ определяется формулой $[v]_C=P_{C\leftarrow B}[v]_B$.

Столбец j этой matrix равен $[b_j]_C$. Это самый надёжный способ построить transition matrix даже для polynomial или matrix spaces.

Если B и C также обозначают square matrices их columns в standard coordinates, то $P_{C\leftarrow B}=C^{-1}B$.

Inverse transition меняет направление, $P_{B\leftarrow C}=(P_{C\leftarrow B})^{-1}$. Composition выполняется $P_{D\leftarrow B}=P_{D\leftarrow C}P_{C\leftarrow B}$.

## 9. Worked example — coordinates in two bases
Пусть $B=((1,1)^T,(1,-1)^T)$, C — standard basis. Тогда $P_{C\leftarrow B}=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$.

Для $[v]_B=(2,1)^T$ standard vector v равен $(3,1)^T$. В обратную сторону $P_{B\leftarrow C}=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$.

Проверка направления — первый column $P_{B\leftarrow C}$ должен быть $[e_1]_B=(1/2,1/2)^T$, а не standard vector b1. Именно такая проверка обнаруживает большинство ошибок с обратной matrix.

## 10. Exam checklist
После reduction подпиши ambient spaces, rank, nullity и basis каждого нужного space. При column basis возвращайся к original A.

Для transition matrix прямо запиши equation с координатами до вычисления. Названия вроде «from B to C» надёжнее сопровождать стрелкой $C\leftarrow B$, поскольку в разных конспектах порядок индексов различается.

# Week 07 · Determinants, Cofactors and the Leibniz Formula
Determinant properties · row operations · minors · cofactor expansion · permutations · block determinants.

## 1. Determinant and invertibility
**Determinant** определён для square matrices и даёт scalar. Для $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ имеем $\det A=ad-bc$. Для 1×1 matrix determinant равен её единственному entry.

$\det I_n=1$. Matrix singular ровно тогда, когда $\det A=0$. Для triangular matrix determinant — произведение diagonal entries, включая нули.

Геометрически absolute determinant — коэффициент изменения n-dimensional volume. Negative determinant означает reversal of orientation. Zero determinant означает схлопывание хотя бы одного направления.

## 2. Row operations and determinant bookkeeping
Row interchange меняет sign determinant. Row scaling на c умножает determinant на c. Row replacement $R_i\gets R_i+cR_j$ при $i\ne j$ determinant не меняет.

Пусть elimination привело A к triangular U с s swaps и scalings $c_1,\ldots,c_k$. Тогда $\det U=(-1)^s(c_1\cdots c_k)\det A$. Сначала запиши это равенство, затем вырази нужный determinant.

Нулевой row/column, два equal rows/columns или linearly dependent rows/columns означают determinant 0. Все row rules аналогично работают с columns.

## 3. Multiplicativity, transpose and scaling
Для square same-size A,B выполняются $\det(AB)=\det A\det B$, $\det A^T=\det A$, $\det(A^{-1})=1/\det A$ при invertible A.

Для $n\times n$ matrix $\det(cA)=c^n\det A$. Каждый row масштабируется на c, поэтому возникает степень n.

$\det(A+B)$ обычно не равно $\det A+\det B$. Determinant linear по одной выбранной row или column, когда все остальные фиксированы. Это **multilinearity**, а не linearity по всей matrix.

Для invertible A и целого k имеем $\det(A^k)=(\det A)^k$, включая отрицательные k.

## 4. Minors and cofactors
Удаление row i и column j даёт $(n-1)\times(n-1)$ **submatrix**. Её determinant называется **minor**, обозначим $M_{ij}$. В рукописных notes символ для submatrix может отличаться от символа её determinant, поэтому уточняй определение.

**Cofactor** равен $C_{ij}=(-1)^{i+j}M_{ij}$. Checkerboard signs начинаются с плюса в позиции (1,1) и чередуются.

Например, для $A=\begin{pmatrix}1&2&3\\0&4&5\\1&0&6\end{pmatrix}$ minor $M_{12}=\det\begin{pmatrix}0&5\\1&6\end{pmatrix}=-5$, поэтому $C_{12}=5$.

## 5. Laplace or cofactor expansion
Разложение по row i — $\det A=\sum_{j=1}^na_{ij}C_{ij}$. Разложение по column j — $\det A=\sum_{i=1}^na_{ij}C_{ij}$.

Выбирай row/column с максимальным числом нулей. Миноры считаются из исходных entries, а signs — по исходным indices.

В предыдущем примере expansion по первой row даёт $1\cdot24+2\cdot5+3\cdot(-4)=22$. Можно проверить elimination или expansion по второй row.

Формула Sarrus годится для 3×3. Продолжать её диагональные произведения на 4×4 нельзя.

## 6. Proving determinant identities
Если в одном column стоит $u+v$, determinant разбивается на сумму двух determinants с u и v на этом месте. Если общий множитель есть у одной row/column, его можно вынести один раз.

Например, после замены $R_2\gets R_2-R_1$, $R_3\gets R_3-R_1$ у $\begin{pmatrix}1&a&a^2\\1&b&b^2\\1&c&c^2\end{pmatrix}$ возникают множители $(b-a)$ и $(c-a)$. Оставшийся 2×2 determinant даёт $(c-b)$. Итог — $(b-a)(c-a)(c-b)$.

Если из matrix family видно, что при $a=b$ две columns совпадают, это помогает обнаружить factor $a-b$. Однако оставшийся factor и общий sign всё равно нужно обосновать.

## 7. Permutations and signs
**Permutation** $\sigma$ переставляет числа $1,\ldots,n$. Всего permutations n!.

**Sign of a permutation** равен $(-1)^s$, где s — число swaps в разложении. Parity не зависит от выбранной последовательности swaps. Практический способ — считать **inversions**, пары $i<j$ с $\sigma(i)>\sigma(j)$.

Для $\sigma=(3,1,2)$ две inversions, поэтому sign +1. Для $\sigma=(2,1,3)$ одна inversion, поэтому sign −1.

## 8. Leibniz Formula
**Leibniz Formula** имеет вид $\det A=\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)\prod_{i=1}^na_{i,\sigma(i)}$.

В каждом произведении ровно один entry из каждой row и каждой column. Для n=3 получается $a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}-a_{13}a_{22}a_{31}-a_{12}a_{21}a_{33}-a_{11}a_{23}a_{32}$.

Формула объясняет multilinearity и смену sign при row swap. Для больших n она полезна в proofs, но elimination обычно короче для численного расчёта.

## 9. Block triangular matrices
Для square diagonal blocks B,D выполняется $\det\begin{pmatrix}B&C\\0&D\end{pmatrix}=\det B\det D$. Аналогично для lower block triangular matrix. B и D не обязаны быть invertible.

Для block diagonal matrix determinant — product determinants blocks. Но произвольный block determinant нельзя считать как $\det(BD-CE)$ без специальных условий.

Связь с LU — если $PA=LU$ с unit lower triangular L и s swaps в P, то $\det A=(-1)^s\prod_i u_{ii}$.

## 10. Exam checklist
Перед expansion проверь, не удобнее ли triangular reduction или block structure. После scalings веди отдельный multiplier.

Для $\det(A-\lambda I)$ меняются только diagonal entries. Для proof с parameter сначала ищи equal/dependent rows и подходящие row replacements.

# Week 08 · Adjugate, Cramer's Rule and Linear Transformations
Adjugate · inverse formula · Cramer's Rule · linearity · kernel · range · injectivity · surjectivity.

## 1. Adjugate matrix
Пусть $C=(C_{ij})$ — cofactor matrix. **Adjugate matrix**, также называемая classical adjoint в части учебников, — $\operatorname{adj}(A)=C^T$.

Transpose обязателен. Для 2×2 matrix $\operatorname{adj}\begin{pmatrix}a&b\\c&d\end{pmatrix}=\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$.

Classical adjoint здесь не означает conjugate transpose. Для complex matrix conjugate transpose обозначают $A^*$ и называют Hermitian adjoint. Это другое понятие.

## 2. Adjugate identity and its proof
Для любой square A, включая singular, $A\operatorname{adj}(A)=\operatorname{adj}(A)A=(\det A)I$.

Entry (i,k) произведения $A\operatorname{adj}(A)$ равен $\sum_ja_{ij}C_{kj}$. При i=k это cofactor expansion determinant. При разных i,k это expansion determinant matrix, в которой row k заменена row i. Две rows совпадают, поэтому determinant 0.

Если $\det A\ne0$, получаем $A^{-1}=\operatorname{adj}(A)/\det A$. Если determinant 0, делить нельзя, хотя сама adjugate определена.

При n≥2 полезна identity $\det(\operatorname{adj}A)=(\det A)^{n-1}$. Для invertible A она следует взятием determinants в adjugate identity, а на singular A продолжается как polynomial identity.

## 3. Cramer's Rule
Для invertible $A\in\mathbb R^{n\times n}$ решение $Ax=b$ задаётся $x_j=\det(A_j(b))/\det A$, где **column j**, а не row, заменена b.

Вывод из inverse formula — j-я координата $(\operatorname{adj}A)b/\det A$ совпадает с cofactor expansion determinant заменённой column.

Для $A=\begin{pmatrix}2&1\\1&-1\end{pmatrix}$ и $b=(5,1)^T$ determinant A равен −3. Замена первой column даёт determinant −6, второй — −3. Поэтому $x=(2,1)^T$.

При singular A обычная Cramer's Rule неприменима. Нулевые determinants всех замен не гарантируют unique solution. Совместность такой системы проверяй elimination.

## 4. Linear transformations
**Linear transformation** $T:V\to W$ удовлетворяет $T(au+bv)=aT(u)+bT(v)$ для всех u,v и scalars a,b. Это объединяет **additivity** и **homogeneity**.

V — **domain**, W — **codomain**. **Range** — фактически полученное множество значений $T(V)$, которое может быть меньше codomain.

Для linear T обязательно $T(0_V)=0_W$, $T(-v)=-T(v)$ и $T(\sum_ic_iv_i)=\sum_ic_iT(v_i)$. Условие T(0)=0 необходимо, но недостаточно. Например, $T(x)=x^2$ даёт ноль в нуле, но не linear.

## 5. Examples and nonexamples
Matrix map $x\mapsto Ax$, differentiation $D:P_n\to P_{n-1}$, definite integration $f\mapsto\int_a^bf$, evaluation $p\mapsto p(c)$ и transpose map $A\mapsto A^T$ над real field linear.

Rotation, reflection, scaling и projection through the origin linear. Translation $x\mapsto Ax+b$ при $b\ne0$ — **affine transformation**.

Для $\mathbb R^2$ counterclockwise rotation на angle $\theta$ задаётся $\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$. Reflection across x-axis — $\operatorname{diag}(1,-1)$, projection onto x-axis — $\operatorname{diag}(1,0)$.

Если operations vector spaces нестандартные, linearity нужно проверять именно относительно этих operations.

## 6. Kernel and image
**Kernel**, $\ker T=\{v\in V\mid T(v)=0_W\}$, — subspace domain. **Image** множества S — $T(S)=\{T(v)\mid v\in S\}$. **Range**, или image of T, — $T(V)$, subspace codomain.

Для matrix map $T(x)=Ax$ имеем $\ker T=\operatorname{Null}(A)$ и $\operatorname{Range}(T)=\operatorname{Col}(A)$.

Для derivative $D:P_3\to P_2$ kernel — constant polynomials, range — всё $P_2$. Для evaluation $T:P_2\to\mathbb R$, $T(p)=p(0)$, kernel — $\operatorname{span}(x,x^2)$, range — $\mathbb R$.

## 7. Injective, surjective and bijective
**Injective**, или one-to-one, означает $T(u)=T(v)\Rightarrow u=v$. Linear T injective ровно тогда, когда $\ker T=\{0_V\}$.

Proof — из $T(u)=T(v)$ следует $T(u-v)=0$. Если kernel trivial, u=v. Обратное следует сравнением v и 0.

**Surjective**, или onto, означает $\operatorname{Range}(T)=W$. **Bijective** означает одновременно injective и surjective. Linear bijection имеет linear inverse.

Для finite-dimensional T rank-nullity принимает вид $\dim V=\dim\ker T+\dim\operatorname{Range}(T)$. Отсюда injectivity требует $\dim V\le\dim W$, surjectivity требует $\dim V\ge\dim W$. При equal finite dimensions injectivity и surjectivity equivalent.

## 8. Worked example — kernel and range
Пусть $T:\mathbb R^3\to\mathbb R^2$ задано $T(x,y,z)=(x+y,y+z)$.

Kernel требует $x=-y$, $z=-y$, поэтому $\ker T=\operatorname{span}((-1,1,-1)^T)$. T не injective.

Для любого $(a,b)$ можно выбрать $(x,y,z)=(a,0,b)$, тогда $T(x,y,z)=(a,b)$. Значит T surjective и rank 2. Проверка rank-nullity — $1+2=3$.

При изменении codomain вывод о surjectivity может измениться, даже если formula T остаётся прежней.

## 9. Composition and inverses
Если $T:U\to V$ и $S:V\to W$ linear, то $S\circ T$ linear. Сначала применяется T, затем S.

Для bijective maps $(S\circ T)^{-1}=T^{-1}\circ S^{-1}$. Если composition injective, то T injective. Если composition surjective, то S surjective.

Image subspace под linear map — subspace. Preimage subspace также subspace. Но preimage одной nonzero точки обычно affine set, как solution set $Ax=b$.

## 10. Exam checklist
Для linearity proof возьми arbitrary vectors и scalars и проверь full linear combination. Для nonlinearity достаточно одного counterexample, часто zero test.

Kernel всегда вычисляется через zero output. Range определяется всеми возможными outputs или span images basis vectors. Всегда указывай domain и codomain, когда обсуждаешь injectivity и surjectivity.

# Week 09 · Matrix Representation and Similarity
Standard matrix · ordered bases · coordinate maps · composition · similarity and change of coordinates.

## 1. Standard matrix of a linear transformation
Для $T:\mathbb R^n\to\mathbb R^m$ **standard matrix** равна $A=[T(e_1)\ \cdots\ T(e_n)]$, где $e_j$ — standard basis vectors domain.

Proof — $x=\sum_jx_je_j$ и linearity дают $T(x)=\sum_jx_jT(e_j)=Ax$. Images basis vectors полностью определяют linear map.

Matrix shape всегда $m\times n$, число rows равно dimension codomain, число columns — dimension domain.

Пример $T(x,y,z)=(x+z,y)$ даёт $A=\begin{pmatrix}1&0&1\\0&1&0\end{pmatrix}$. Первый column — T(e1), а не coefficients первой output coordinate.

## 2. Matrix relative to general bases
Пусть $B=(b_1,\ldots,b_n)$ — ordered basis V, $C=(c_1,\ldots,c_m)$ — ordered basis W. **Matrix representation** $[T]_{C\leftarrow B}$ определяется $[T(v)]_C=[T]_{C\leftarrow B}[v]_B$.

Её j-й column — $[T(b_j)]_C$. Алгоритм состоит из трёх действий — возьми b_j как vector, примени T, вырази результат в C. Повтори для всех j.

При polynomial spaces нельзя просто выписать coefficients в standard powers, если output basis C другая.

## 3. Worked example — differentiation between polynomial spaces
Возьми $T:P_2\to P_1$, $T(p)=p'$, с bases $B=(1,x,x^2)$ и $C=(1,x)$.

Images равны 0, 1, 2x. Поэтому $[T]_{C\leftarrow B}=\begin{pmatrix}0&1&0\\0&0&2\end{pmatrix}$.

Для $p=3-2x+5x^2$ имеем $[p]_B=(3,-2,5)^T$. Умножение даёт $( -2,10)^T$, что соответствует $p'=-2+10x$.

Нулевой column имеет смысл — первый basis vector лежит в kernel. Здесь kernel constants, rank 2, nullity 1.

## 4. Conversion from a standard matrix
Если B,C — square basis matrices в standard coordinates и A — standard matrix T, то $[T]_{C\leftarrow B}=C^{-1}AB$.

Путь координат объясняет порядок. Начни с $[v]_B$, умножь на B, чтобы получить v, затем на A, чтобы получить T(v), затем на $C^{-1}$, чтобы перейти к C-coordinates.

Если bases принадлежат proper subspaces и basis matrices rectangular, формулу с ordinary inverse использовать нельзя. Решай coordinates output vector в basis C по определению.

## 5. Composition and matrix multiplication
Для $T:U\to V$ и $S:V\to W$ при согласованных bases $[S\circ T]_{D\leftarrow B}=[S]_{D\leftarrow C}[T]_{C\leftarrow B}$.

Intermediate basis C должна совпадать в двух representations. Если одна matrix выдаёт coordinates в другом basis, между ними нужна transition matrix.

Если T isomorphism, matrix square invertible и $[T^{-1}]_{B\leftarrow C}=([T]_{C\leftarrow B})^{-1}$.

## 6. Change of basis for one operator
Для **linear operator** $T:V\to V$ обычно используют один basis для входа и выхода. Пусть $A_B=[T]_{B\leftarrow B}$, $A_C=[T]_{C\leftarrow C}$, а $P=P_{C\leftarrow B}$.

Тогда $A_C=PA_BP^{-1}$. Сначала из C-coordinates вернись в B через $P^{-1}$, примени $A_B$, затем вернись в C через P.

Если вместо P определить $S=P_{B\leftarrow C}$, та же formula записывается $A_C=S^{-1}A_BS$. Различие записей связано только с направлением transition matrix.

## 7. Similar matrices and invariants
Square matrices A,B **similar**, если $B=S^{-1}AS$ для invertible S. Они представляют один linear operator в разных ordered bases.

Similarity сохраняет determinant, trace, rank, characteristic polynomial, eigenvalues with algebraic multiplicities и dimensions eigenspaces.

Например, $\det(B-\lambda I)=\det(S^{-1}(A-\lambda I)S)=\det(A-\lambda I)$.

Одинаковые trace, determinant или eigenvalues сами по себе не гарантируют similarity. $I_2$ и $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ имеют одинаковый characteristic polynomial, но matrix, similar identity, обязана быть identity.

## 8. Similarity versus other matrix relations
**Row equivalence** означает multiplication слева на invertible matrix. **Similarity** использует inverse factors по двум сторонам. **Congruence** имеет вид $B=S^TAS$ и появляется в quadratic forms.

Эти relations решают разные задачи. Row reduction сохраняет solution structure homogeneous system и rank, но не обязана сохранять eigenvalues. Поэтому eigenvalues нельзя вычислять как diagonal entries обычной REF.

Для orthogonal S имеем $S^{-1}=S^T$, и orthogonal similarity одновременно выглядит как congruence. Это специальный случай, а не общее равенство понятий.

## 9. Worked example — swapping basis vectors
Пусть в B matrix T равна $A_B=\operatorname{diag}(2,5)$. Новый basis C состоит из vectors B в обратном порядке.

Transition P равна $\begin{pmatrix}0&1\\1&0\end{pmatrix}$, inverse P совпадает с P. Тогда $A_C=PA_BP^{-1}=\operatorname{diag}(5,2)$.

Operator остался тем же. Изменились coordinate labels. Этот пример помогает понимать diagonalization — выбирается basis, в котором action operator описывается проще.

## 10. Exam checklist
Сначала подпиши bases у обеих сторон equation $[T(v)]_C=M[v]_B$. Затем строй matrix по columns.

В задачах с composition и сменой basis выпиши полный путь coordinates. Проверка на одном или всех basis vectors эффективнее запоминания порядка inverses без определения.

# Week 10 · Inner Products and Orthogonality
Dot product · norm · distance · inner product axioms · Cauchy–Schwarz · orthogonal complement · fundamental subspaces.

## 1. Euclidean dot product, norm and distance
В $\mathbb R^n$ **dot product** равен $x\cdot y=x^Ty=\sum_ix_iy_i$. **Euclidean norm** $\|x\|=\sqrt{x^Tx}$, **distance** $d(x,y)=\|x-y\|$.

Для nonzero x,y **angle** определяется $\cos\theta=(x^Ty)/(\|x\|\|y\|)$. Нулевой vector orthogonal каждому vector в смысле zero dot product, но angle с ним не определяется.

Пример $x=(1,2,-1)^T$, $y=(3,1,4)^T$ даёт $x^Ty=1$, $\|x\|=\sqrt6$, $\|y\|=\sqrt{26}$.

## 2. General real inner product
**Inner product** $\langle u,v\rangle$ на real vector space удовлетворяет positive definiteness, symmetry и linearity.

- $\langle v,v\rangle\ge0$, equality ровно при v=0.
- $\langle u,v\rangle=\langle v,u\rangle$.
- $\langle au+bv,w\rangle=a\langle u,w\rangle+b\langle v,w\rangle$.

Symmetry даёт linearity во втором argument. **Inner product space** — vector space с выбранным inner product. Один и тот же vector space может иметь разные inner products, а значит разные norms, angles и orthogonality.

## 3. Examples beyond column vectors
Для matrices **Frobenius inner product** равен $\langle A,B\rangle=\sum_{ij}a_{ij}b_{ij}=\operatorname{tr}(A^TB)$. Его norm — square root sum squares entries.

Для real continuous functions $\langle f,g\rangle=\int_a^bf(x)g(x)\,dx$ при a<b. Положительность использует continuity — nonzero continuous f имеет positive integral square.

Для $\langle x,y\rangle=x^TWy$ real matrix W должна быть symmetric positive definite. Diagonal weights должны быть strictly positive.

Формула $x_1y_1-x_2y_2$ нарушает positive definiteness. Формула $(x_1+x_2)(y_1+y_2)$ может быть нулевой на nonzero vector $(1,-1)$, поэтому тоже не inner product.

## 4. Norm identities and inequalities
Induced norm $\|v\|=\sqrt{\langle v,v\rangle}$ удовлетворяет $\|av\|=|a|\|v\|$.

**Cauchy–Schwarz inequality** — $|\langle u,v\rangle|\le\|u\|\|v\|$, equality ровно для linearly dependent u,v.

Короткий proof при v≠0 использует $w=u-\langle u,v\rangle v/\langle v,v\rangle$. Неотрицательность $\langle w,w\rangle$ даёт $\|u\|^2-\langle u,v\rangle^2/\|v\|^2\ge0$.

**Triangle inequality** — $\|u+v\|\le\|u\|+\|v\|$. Раскрой square norm и примени Cauchy–Schwarz к mixed term.

## 5. Orthogonal vectors and the Pythagorean Theorem
**Orthogonal** означает $\langle u,v\rangle=0$. Тогда **Pythagorean Theorem** даёт $\|u+v\|^2=\|u\|^2+\|v\|^2$, и такая же formula верна для разности.

Для pairwise orthogonal vectors $\|\sum_iv_i\|^2=\sum_i\|v_i\|^2$. Обязательно учитывай squares norms, а не складывай сами lengths.

В function space orthogonality означает zero integral product. Например, 1 и x orthogonal на $[-1,1]$, потому что integral нечётной function равен нулю.

## 6. Projection onto one direction
Для nonzero u **orthogonal projection** b onto span(u) равна $p=\frac{\langle b,u\rangle}{\langle u,u\rangle}u$.

Derivation — p=cu и residual b−cu orthogonal u, поэтому $\langle b,u\rangle-c\langle u,u\rangle=0$.

p — vector, c — coefficient, а **scalar component** вдоль unit direction $u/\|u\|$ равна $\langle b,u\rangle/\|u\|$. Эти три величины могут различаться.

Пример $b=(4,2)^T$, $u=(1,1)^T$ даёт c=3, p=(3,3), residual (1,−1). Residual orthogonal u.

## 7. Orthogonal subspaces and complements
Subspaces U,W **orthogonal**, если каждый u orthogonal каждому w. Достаточно проверить pairs basis vectors двух spaces.

**Orthogonal complement** $W^\perp=\{v\mid\langle v,w\rangle=0\text{ for all }w\in W\}$. Это subspace. В finite-dimensional inner product space $\dim W+\dim W^\perp=\dim V$, $(W^\perp)^\perp=W$ и $W\cap W^\perp=\{0\}$.

Последнее следует из $\langle x,x\rangle=0$ для vector одновременно в W и complement. При этом trivial intersection само по себе не означает orthogonality.

## 8. Fundamental Subspace Theorem
Для real $A\in\mathbb R^{m\times n}$ имеем $\operatorname{Null}(A)=\operatorname{Row}(A)^\perp$ и $\operatorname{Null}(A^T)=\operatorname{Col}(A)^\perp$.

Proof первой identity — Ax=0 означает, что x orthogonal каждой row of A, а значит любой их linear combination. Обратно, orthogonality всем rows даёт каждую equation Ax=0.

Отсюда $\mathbb R^n=\operatorname{Row}(A)\oplus\operatorname{Null}(A)$ и $\mathbb R^m=\operatorname{Col}(A)\oplus\operatorname{Null}(A^T)$.

Первая decomposition относится к domain, вторая — к codomain. Их dimensions соответственно r,n−r и r,m−r.

## 9. Computing an orthogonal complement
Если $W=\operatorname{span}(w_1,\ldots,w_k)\subseteq\mathbb R^n$, построй $B=[w_1\ \cdots\ w_k]$. Тогда $W^\perp=\operatorname{Null}(B^T)$.

Для $W=\operatorname{span}((1,1,0)^T,(0,1,1)^T)$ equations имеют вид $x+y=0$, $y+z=0$. Получаем complement basis $(-1,1,-1)^T$.

Для plane $n^Tx=0$ при n≠0 complement равен span(n). Distance point b до этого plane — $|n^Tb|/\|n\|$. Для affine plane $n^Tx=d$ distance равна $|n^Tb-d|/\|n\|$.

## 10. Exam checklist
Перед integral или dot product уточни inner product в условии. Нормировка должна использовать именно этот inner product.

Для counterexample к axioms найди nonzero vector с zero/negative self-product или пару, нарушающую symmetry/linearity. Для complement решай homogeneous equations по generators.

# Week 11 · Projections, Orthonormal Bases and Least Squares
Orthogonal sets · Fourier coefficients · orthogonal matrices · direct sums · normal equations · regression.

## 1. Orthogonal and orthonormal sets
**Orthogonal set** состоит из nonzero pairwise orthogonal vectors. **Orthonormal set** дополнительно имеет unit norm у каждого vector.

Любой orthogonal set LI. Если $\sum_ic_iu_i=0$, возьми inner product с $u_j$. Все mixed terms исчезают, остаётся $c_j\|u_j\|^2=0$, значит $c_j=0$.

Чтобы orthogonal set стало orthonormal, замени каждый vector на $u_i/\|u_i\|$. Простая нормировка arbitrary LI set не делает его orthogonal.

## 2. Coordinates, Fourier coefficients and Parseval's identity
Если $q_1,\ldots,q_k$ orthonormal basis W и x∈W, то $x=\sum_i\langle x,q_i\rangle q_i$.

Coefficients $\langle x,q_i\rangle$ называют **Fourier coefficients** в этом finite-dimensional context. **Parseval's identity** даёт $\|x\|^2=\sum_i|\langle x,q_i\rangle|^2$.

Для orthogonal, но не normalized basis coefficient равен $\langle x,u_i\rangle/\langle u_i,u_i\rangle$.

Если x не обязан лежать в W, та же сумма даёт projection onto W, а не обязательно сам x. Тогда **Bessel's inequality** утверждает $\sum_i|\langle x,q_i\rangle|^2\le\|x\|^2$.

## 3. Projection Theorem and direct sums
**Direct sum** $V=U\oplus W$ означает, что каждый vector uniquely записывается u+w. Для двух subspaces это equivalent условиям $V=U+W$ и $U\cap W=\{0\}$.

В finite-dimensional inner product space $V=W\oplus W^\perp$. Это **Orthogonal Decomposition Theorem**. Projection p∈W и residual r∈$W^\perp$ uniquely определяются equation b=p+r.

Для любого y∈W имеем $\|b-y\|^2=\|r\|^2+\|p-y\|^2$, потому что r orthogonal p−y. Поэтому p — unique nearest vector in W.

## 4. Projection matrices
Пусть columns $Q\in\mathbb R^{m\times r}$ orthonormal. Тогда $Q^TQ=I_r$, projection matrix onto Col(Q) равна $P=QQ^T$.

P symmetric и **idempotent**, $P^T=P$, $P^2=P$. Range P равен W, kernel P равен $W^\perp$. $I-P$ project onto complement.

Если columns B independent, но не orthonormal, то $P=B(B^TB)^{-1}B^T$. Эта formula требует full column rank B.

Произвольная idempotent matrix задаёт projection вдоль некоторого complement. Для Euclidean orthogonal projection также нужна symmetry.

## 5. Orthogonal matrices
Square Q **orthogonal**, если $Q^TQ=I$, equivalent $Q^{-1}=Q^T$. Её columns и rows — orthonormal bases.

Q сохраняет inner products, lengths, distances и angles. $\det Q=\pm1$, а не обязательно +1. Reflection и rotation обе могут быть orthogonal.

Для rectangular tall Q с orthonormal columns термин в lecture notes — **semi-orthogonal**. У неё $Q^TQ=I$, но $QQ^T$ — projection, а не identity на всём codomain. При этом $\|Qx\|=\|x\|$ для domain vectors.

## 6. Least-squares problem and residual
Если Ax=b inconsistent, ищут x, минимизирующий $\|b-Ax\|^2$. Это **least-squares solution** $\hat x$. **Residual** $r=b-A\hat x$.

По Projection Theorem fitted vector $A\hat x$ должен быть projection b onto Col(A), поэтому residual orthogonal Col(A).

Следовательно, $A^T(b-A\hat x)=0$. Получаем **normal equations** $A^TA\hat x=A^Tb$. Они всегда consistent над $\mathbb R$.

При full column rank A матрица $A^TA$ invertible, и $\hat x=(A^TA)^{-1}A^Tb$. Без full column rank normal equations решаются elimination, а ordinary inverse в формуле недопустим.

## 7. Uniqueness and all minimizers
Fitted vector $A\hat x$ unique даже при dependent columns. Coefficients $\hat x$ unique ровно при trivial null space A.

Если $\hat x_0$ — одно minimizer, то все minimizers имеют вид $\hat x_0+z$ при $z\in\operatorname{Null}(A)$. Они дают один и тот же fitted vector.

Это различие важно для задач, где спрашивают «unique least-squares approximation» и «unique least-squares coefficients». Для первого достаточно проекции на finite-dimensional subspace, для второго нужна independence выбранных generators.

## 8. Worked example — fitting a line
Для data points $(0,1),(1,2),(2,2)$ подбирай $y=\alpha+\beta x$. **Design matrix** $A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$, data vector b=(1,2,2).

Normal equations — $\begin{pmatrix}3&3\\3&5\end{pmatrix}\begin{pmatrix}\alpha\\\beta\end{pmatrix}=\begin{pmatrix}5\\6\end{pmatrix}$. Вычитание даёт $2\beta=1$, значит $\beta=1/2$, $\alpha=7/6$.

Fitted values равны $(7/6,5/3,13/6)^T$, residual $(-1/6,1/3,-1/6)^T$. Сумма residuals равна 0 и weighted sum по x тоже 0, что проверяет $A^Tr=0$.

Least-squares error $\|r\|^2=1/6$. Если model через начало координат, столбец ones нужно убрать, и результат изменится.

## 9. Least squares in function spaces
Projection formulas работают и в polynomial/function spaces с указанным inner product.

На $[-1,1]$ с $\langle f,g\rangle=\int_{-1}^1fg$ лучшая approximation $x^2$ из span(1,x) равна constant $1/3$. Basis 1,x orthogonal, поэтому coefficients равны $(\int x^2)/(\int1)=1/3$ и $(\int x^3)/(\int x^2)=0$.

Residual $x^2-1/3$ orthogonal обоим basis functions. Это та же normal equation geometry, а не отдельная идея.

## 10. Exam checklist
Сначала выпиши model и order coefficients, затем design matrix. Проверяй $A^Tr=0$ после решения.

Не используй inverse $A^TA$ без rank condition. Для orthonormal columns projection $QQ^Tb$ сразу даёт fitted vector, а coefficient vector равен $Q^Tb$.

# Week 12 · Gram–Schmidt, QR and Eigenvalues
Orthogonalization · full and reduced QR · eigenspaces · characteristic polynomial · trace · eigenvalue properties.

## 1. Gram–Schmidt process
Из LI vectors $a_1,\ldots,a_n$ строится orthonormal basis того же span.

Положи $u_1=a_1$, $q_1=u_1/\|u_1\|$. Для j≥2 вычисляй $u_j=a_j-\sum_{i<j}\langle a_j,q_i\rangle q_i$, затем $q_j=u_j/\|u_j\|$.

У каждого шага смысл — убрать из текущего vector все components вдоль уже построенных directions. Поэтому $u_j$ orthogonal предыдущим q_i. Spans первых j исходных и новых vectors совпадают.

Если работаешь с ненормированными orthogonal u_i, projection term должен быть $\langle a_j,u_i\rangle u_i/\langle u_i,u_i\rangle$.

## 2. Zero residual and dependence
Если $u_j=0$, текущий a_j лежит в span предыдущих. Normalization невозможна. Для построения basis span dependent list такой vector пропускают.

Если условие гарантирует LI input, zero residual означает ошибку вычислений. Order исходных vectors влияет на конкретный orthonormal basis.

В numerical computation modified Gram–Schmidt вычитает projections последовательно из текущего residual и обычно устойчивее classical form. Для ручных задач обе формы в exact arithmetic совпадают.

## 3. Worked example — Gram–Schmidt
Пусть $a_1=(1,1,0)^T$, $a_2=(1,0,1)^T$. Тогда $q_1=(1,1,0)^T/\sqrt2$ и $r_{12}=q_1^Ta_2=1/\sqrt2$.

Residual $u_2=(1/2,-1/2,1)^T$, norm $\sqrt{3/2}$. Поэтому $q_2=(1,-1,2)^T/\sqrt6$.

Проверки — $q_1^Tq_2=0$, обе norms равны 1, а $a_2=(1/\sqrt2)q_1+\sqrt{3/2}q_2$.

## 4. Gram–Schmidt for polynomials
В $P_2$ с integral inner product на $[-1,1]$ начни с 1,x,x². Первый normalized vector $q_1=1/\sqrt2$.

x orthogonal 1, и norm x равна $\sqrt{2/3}$, поэтому $q_2=\sqrt{3/2}x$.

Из x² вычти projection на constant, получишь $u_3=x^2-1/3$. Его norm squared равна $8/45$, поэтому $q_3=\sqrt{5/8}(3x^2-1)$.

Все coefficients здесь определяются integrals, а не dot product списков polynomial coefficients.

## 5. QR decomposition
Для $A\in\mathbb R^{m\times n}$ с m≥n и independent columns Gram–Schmidt даёт **reduced QR**, $A=QR$, где Q имеет shape m×n, $Q^TQ=I_n$, а R — n×n upper triangular с positive diagonal.

Entries R равны $r_{ij}=q_i^Ta_j$ при i≤j и 0 при i>j. Diagonal $r_{jj}=\|u_j\|$.

**Full QR** дополняет Q до m×m orthogonal matrix, а R имеет shape m×n. В lecture notes reduced form также называется narrow QR.

При m<n нельзя иметь n orthonormal columns в $\mathbb R^m$. Но full QR с m×m orthogonal Q и upper trapezoidal R размера m×n возможна. Ограничение относится к reduced form с n orthonormal columns.

## 6. QR and least squares
При reduced QR full-column-rank A normal equations equivalent $R\hat x=Q^Tb$.

Действительно, $A^TA=R^TR$, $A^Tb=R^TQ^Tb$, и invertibility R позволяет сократить $R^T$. Решай upper triangular system back substitution.

Fitted vector $A\hat x=QQ^Tb$. Residual $(I-QQ^T)b$. Этот путь сохраняет геометрический смысл и не требует явно вычислять inverse.

Для example выше $R=\begin{pmatrix}\sqrt2&1/\sqrt2\\0&\sqrt{3/2}\end{pmatrix}$, и проверка QR восстанавливает columns a1,a2.

## 7. Eigenvalues and eigenvectors
Для square A число $\lambda$ — **eigenvalue**, если существует **eigenvector** $v\ne0$ с $Av=\lambda v$.

**Eigenspace** $E_\lambda=\operatorname{Null}(A-\lambda I)$ содержит zero vector, хотя zero vector сам eigenvector не является.

Eigenvector задаёт invariant line. Отрицательное real eigenvalue меняет направление на противоположное, нулевое отправляет vector в ноль.

## 8. Characteristic polynomial and computation
**Characteristic polynomial** можно определить как $p_A(t)=\det(tI-A)$ или как $\det(A-tI)$. Они отличаются общим sign $(-1)^n$ и имеют одинаковые roots.

**Characteristic equation** $p_A(\lambda)=0$ даёт eigenvalues. После этого для каждого distinct eigenvalue реши $(A-\lambda I)v=0$ и запиши basis eigenspace.

Пример $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ имеет polynomial $t^2-4t+3=(t-3)(t-1)$. Eigenspaces — span(1,1) при 3 и span(1,−1) при 1.

Triangular matrix имеет eigenvalues diagonal entries с multiplicities. Нельзя получать их из обычной REF, потому что row equivalence не сохраняет eigenvalues.

## 9. Trace, determinant and field of eigenvalues
**Trace** $\operatorname{tr}A=\sum_ia_{ii}$. Если eigenvalues считать над $\mathbb C$ с algebraic multiplicities, то $\sum_i\lambda_i=\operatorname{tr}A$ и $\prod_i\lambda_i=\det A$.

Это полезные проверки вычисленных roots, но не полный способ найти eigenvectors.

Real matrix может иметь complex eigenvalues. Например, rotation на 90° имеет polynomial $t^2+1$, roots $\pm i$ и не имеет real eigenvectors. Вопрос diagonalization зависит от scalar field.

## 10. Eigenvalue identities and independence theorem
Если $Av=\lambda v$, то $A^kv=\lambda^kv$ и $p(A)v=p(\lambda)v$ для polynomial p. Для invertible A eigenvalue inverse равен $1/\lambda$ на том же vector.

A и $A^T$ имеют same characteristic polynomial, но их eigenvectors в общем случае различаются. Similar matrices имеют same eigenvalues, а переход B=$S^{-1}AS$ переводит v в $S^{-1}v$.

Eigenvectors для distinct eigenvalues LI. Proof использует shortest nontrivial relation $\sum_ic_iv_i=0$. Применение A и вычитание одного eigenvalue, умноженного на исходную relation, устраняет один vector и даёт противоречие minimality.

## 11. Common exam deductions
Если $A^2=A$, eigenvalues могут быть только 0 или 1. Если $A^k=0$, все eigenvalues нулевые. Обратное последнего факта не означает A=0.

Если $ABv=\lambda v$ при $\lambda\ne0$, то Bv≠0 и $BA(Bv)=\lambda Bv$. Поэтому nonzero eigenvalues AB и BA связаны даже при rectangular compatible factors.

Для square matrices trace identity $\operatorname{tr}(AB)=\operatorname{tr}(BA)$ даёт быстрый proof невозможности $AB-BA=I$ над real/complex field.

# Week 13 · Diagonalization, the Spectral Theorem and Complex Matrices
Eigenbasis · algebraic and geometric multiplicities · defective matrices · orthogonal diagonalization · Hermitian matrices.

## 1. Diagonalizable matrices and eigenbases
Matrix A **diagonalizable over $\mathbb F$**, если $A=XDX^{-1}$ с invertible X и diagonal D над тем же field.

Равенство equivalent $AX=XD$. Если columns X равны $v_j$, а diagonal entries D равны $\lambda_j$, то column-by-column оно означает $Av_j=\lambda_jv_j$.

Следовательно, A diagonalizable ровно тогда, когда существует **eigenbasis** из n LI eigenvectors. Columns X и entries D нужно располагать в согласованном порядке.

Decomposition не unique. Можно переставлять eigenvectors вместе с eigenvalues, масштабировать columns X на nonzero scalars и менять basis внутри repeated eigenspace.

## 2. Algebraic and geometric multiplicity
**Algebraic multiplicity**, AM, eigenvalue λ — его multiplicity as root characteristic polynomial.

**Geometric multiplicity**, GM, равна $\dim E_\lambda=\operatorname{nullity}(A-\lambda I)$. Для eigenvalue $1\le GM\le AM$.

A diagonalizable ровно тогда, когда characteristic polynomial splits over chosen field и для каждого eigenvalue GM=AM. Equivalent criterion — сумма dimensions distinct eigenspaces равна n.

Если есть n distinct eigenvalues над field, diagonalizability гарантирована. Повторные eigenvalues сами по себе не запрещают diagonalization.

## 3. Worked example — a defective matrix
Для $A=\begin{pmatrix}2&1\\0&2\end{pmatrix}$ eigenvalue 2 имеет AM=2. Но $(A-2I)v=0$ требует $v_2=0$, поэтому eigenspace span(e1) имеет GM=1.

Eigenbasis не существует. Такая matrix **defective**. Использование одного eigenvector дважды в X делает X singular и не решает проблему.

Для contrast within this criterion, $2I_2$ имеет AM=2 и GM=2, поэтому diagonalizable. Разница определяется eigenspace dimension.

## 4. Diagonalization algorithm
Вычисли characteristic polynomial, перечисли distinct roots с AM и найди basis каждого eigenspace. Сравни GM с AM.

Если total independent eigenvectors меньше n, остановись с выводом not diagonalizable. Если их n, составь X из eigenvectors и D из matching eigenvalues.

Проверь $AX=XD$. Это проверяет каждый eigenpair и обычно проще вычисления $XDX^{-1}$.

Для $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ можно взять $X=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$, $D=\operatorname{diag}(3,1)$.

## 5. Powers, polynomials and limits
Из $A=XDX^{-1}$ следует $A^k=XD^kX^{-1}$, поскольку соседние $X^{-1}X$ сокращаются. Для invertible A это верно и для negative integer k.

Polynomial matrix $p(A)=Xp(D)X^{-1}$. В частности, eigenbasis превращает повторные matrix products в scalar powers.

Если $|\lambda_i|<1$ для всех i, то $A^k\to0$ при diagonalizable A. Если один eigenvalue равен 1, а остальные по modulus меньше 1, сохраняется component начального vector вдоль соответствующего eigenspace.

При других eigenvalues на unit circle могут быть oscillations. Для defective matrices дополнительно возникают polynomial factors по k, поэтому reasoning только по $D^k$ требует существования diagonalization.

## 6. Orthogonal diagonalization and the real Spectral Theorem
**Spectral Theorem** для real symmetric A утверждает существование orthogonal Q и real diagonal D, таких что $A=QDQ^T$.

Обратно, если real A имеет такое decomposition, то $A^T=QD^TQ^T=A$. Поэтому real matrix orthogonally diagonalizable ровно тогда, когда symmetric.

Eigenvectors distinct eigenvalues of symmetric A orthogonal. Proof — $\lambda u^Tv=(Au)^Tv=u^TAv=\mu u^Tv$, поэтому $(\lambda-\mu)u^Tv=0$.

Для repeated eigenvalue внутри eigenspace выбери orthonormal basis через Gram–Schmidt. LI vectors из разных eigenspaces уже orthogonal, поэтому смешивать их в Gram–Schmidt не нужно.

## 7. Worked example — orthonormal eigenvectors
Для $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ normalized eigenvectors $q_1=(1,1)^T/\sqrt2$, $q_2=(1,-1)^T/\sqrt2$.

Положи $Q=(q_1\ q_2)$ и $D=\operatorname{diag}(3,1)$. Тогда $Q^TQ=I$, $Q^TAQ=D$ и $A=QDQ^T$.

**Spectral decomposition** также записывается $A=\sum_i\lambda_iq_iq_i^T$. Каждый $q_iq_i^T$ — rank-one orthogonal projector на eigenvector direction. При repeated eigenvalue можно объединить projectors всего eigenspace.

## 8. Complex scalars and conjugate transpose
Для complex $z=a+bi$ conjugate $\bar z=a-bi$. **Conjugate transpose** matrix — $A^*=\overline A^T$.

В этих конспектах complex inner product выбран как $\langle x,y\rangle=x^*y$. Он conjugate-linear в первом argument и linear во втором. Некоторые textbooks используют обратную convention, поэтому проверяй definitions при работе с coefficients.

Norm $\|x\|^2=x^*x=\sum_i|x_i|^2$. Для x=(1,i) обычное $x^Tx=0$, но $x^*x=2$. Именно conjugation обеспечивает positive definiteness.

Правила — $(AB)^*=B^*A^*$, $(A^*)^*=A$, $(cA)^*=\bar cA^*$.

## 9. Hermitian and unitary matrices
**Hermitian matrix** удовлетворяет $A^*=A$. Diagonal entries real, противоположные off-diagonal entries complex conjugates.

**Unitary matrix** U удовлетворяет $U^*U=I$, поэтому $U^{-1}=U^*$. Она сохраняет complex inner products и norms. Real orthogonal matrix — частный случай unitary.

Для Hermitian A quantity $x^*Ax$ real, потому что её complex conjugate равна $x^*A^*x=x^*Ax$.

Если Av=λv и v≠0, то $\lambda=(v^*Av)/(v^*v)$ real. Eigenvectors distinct eigenvalues Hermitian matrix orthogonal в complex inner product.

## 10. Complex Spectral Theorem
Hermitian A имеет unitary diagonalization $A=UDU^*$ с real diagonal D. Это complex analogue real symmetric spectral theorem.

Более общее утверждение — complex matrix unitarily diagonalizable ровно тогда, когда **normal**, $A^*A=AA^*$. Hermitian и unitary matrices normal.

Для unitary matrix любой eigenvalue имеет modulus 1, поскольку $\|Uv\|=\|v\|=|\lambda|\|v\|$. Это не означает, что все eigenvalues real.

Example $A=\begin{pmatrix}2&i\\-i&2\end{pmatrix}$ Hermitian, eigenvalues 3 и 1, normalized eigenvectors $(i,1)^T/\sqrt2$ и $(-i,1)^T/\sqrt2$. Они orthogonal по conjugate inner product.

## 11. Schur form and the scalar field
**Complex Schur Theorem** даёт $A=UTU^*$ для любой complex square A, где U unitary, T upper triangular. Diagonal entries T — eigenvalues A.

Для real matrix без real eigenvalues нельзя в общем случае получить real upper triangular matrix через orthogonal similarity. Например, rotation на 90° имеет eigenvalues ±i, а diagonal real triangular matrix была бы real.

**Real Schur form** имеет real upper quasi-triangular T с blocks 1×1 и 2×2. Если все eigenvalues real, возможно real upper triangular form. Для real symmetric A получается diagonal form.

Эта field qualification нужна при чтении общего triangularization argument из Chapter 23. Symmetric spectral theorem остаётся применимым без additional assumptions.

## 12. Exam checklist
Всегда указывай field diagonalization, проверяй matching order columns X и diagonal D, а для orthogonal/unitary decomposition также normalization.

Repeated eigenvalues требуют нахождения полного basis eigenspace. Arbitrary eigenvectors repeated eigenvalue не обязаны быть orthogonal. Symmetric/Hermitian condition даёт право выбрать orthonormal eigenbasis.

# Week 14 · Quadratic Forms, Definiteness and Singular Value Decomposition
Associated symmetric matrix · principal minors · Sylvester's Criterion · principal axes · SVD · pseudoinverse.

## 1. Quadratic forms and the associated matrix
**Quadratic form** — homogeneous polynomial degree 2, $q(x)=x^TAx$. Её можно uniquely представить symmetric A над $\mathbb R$.

Diagonal entries равны coefficients $x_i^2$. Coefficient смешанного $x_ix_j$ при i≠j равен $2a_{ij}$, поскольку symmetric entries участвуют дважды.

Пример $q(x,y,z)=x^2+4xy+y^2+2xz+2yz+2z^2$ соответствует $A=\begin{pmatrix}1&2&1\\2&1&1\\1&1&2\end{pmatrix}$.

Для arbitrary square B имеем $x^TBx=x^T((B+B^T)/2)x$. Skew-symmetric part даёт ноль. Поэтому анализ формы относится к symmetric part.

## 2. Orthogonal changes of coordinates and principal axes
Для symmetric A возьми spectral decomposition $A=QDQ^T$. Замена $x=Qy$, equivalent $y=Q^Tx$, даёт $q(x)=y^TDy=\sum_i\lambda_iy_i^2$.

Columns Q задают **principal axes**. Orthogonal change сохраняет lengths и angles. Если для геометрии нужен rotation, а не reflection, можно изменить sign одного eigenvector так, чтобы determinant Q стал +1.

Не путай направление замены x=Qy с y=Qx. Оба basis conventions возможны, но equation формы нужно преобразовать последовательно.

## 3. Definiteness classification
Для symmetric A рассматривают sign q(x) на всех nonzero x.

- **Positive definite**, PD — $q(x)>0$ всегда.
- **Positive semidefinite**, PSD — $q(x)\ge0$ всегда.
- **Negative definite**, ND — $q(x)<0$ всегда.
- **Negative semidefinite**, NSD — $q(x)\le0$ всегда.
- **Indefinite** — q принимает и positive, и negative values.

Definite matrices являются semidefinite соответствующего sign. Для «semidefinite but not definite» дополнительно нужен nonzero vector с q(x)=0.

Zero matrix одновременно PSD и NSD, но не definite и не indefinite. Existence zero eigenvalue сама по себе не отличает PSD от indefinite.

## 4. Eigenvalue test and its proof
A positive definite ровно тогда, когда все eigenvalues positive. A PSD ровно тогда, когда все eigenvalues nonnegative. Аналогично для negative cases. A indefinite ровно тогда, когда есть eigenvalues обоих signs.

Proof через principal axes — q становится суммой $\lambda_iy_i^2$. Если все coefficients positive, сумма strictly positive на nonzero y. Если один eigenvalue negative, подстановка его eigenvector даёт negative q.

Положительный determinant необходим для PD, но недостаточен. Например, diag(−1,−1) имеет determinant +1 и negative definite. Positive diagonal entries тоже недостаточны, как показывает $\begin{pmatrix}1&2\\2&1\end{pmatrix}$.

## 5. Principal submatrices and principal minors
**Principal submatrix** получается выбором одинакового index set S для rows и columns. Её determinant — **principal minor**.

**Leading principal submatrix** использует первые k indices, а её determinant обозначим $\Delta_k$. Leading principal minors — только часть всех principal minors.

Для 3×3 principal minor по indices {1,3} использует rows и columns 1,3. Это не cofactor minor, где удаляются независимо выбранные row и column.

Если A PD, то любая principal submatrix PD. Proof — vector меньшего размера дополни zeros в остальные positions и примени positivity исходной формы.

## 6. Sylvester's Criterion
Для real symmetric A **Sylvester's Criterion** утверждает PD ровно тогда, когда $\Delta_1>0,\ldots,\Delta_n>0$.

ND equivalent чередованию signs $(-1)^k\Delta_k>0$ для каждого k. Это PD criterion для −A.

Для PSD нужно nonnegativity **всех** principal minors, а не только leading. Для NSD требуется $(-1)^{|S|}\det A_S\ge0$ для всех principal index sets S.

Counterexample к проверке только leading minors для PSD — $\operatorname{diag}(0,-1)$. Leading minors 0,0, но форма отрицательна на e2. Principal minor по {2} равен −1 и обнаруживает ошибку.

## 7. Worked example — a parameter condition
Для $A=\begin{pmatrix}1&1\\1&a\end{pmatrix}$ leading minors равны 1 и a−1. Поэтому PD ровно при a>1.

При a=1 форма $(x+y)^2$ PSD but not PD. При a<1 determinant negative, поэтому eigenvalues имеют разные signs и форма indefinite.

Для $B=\begin{pmatrix}-2&1&1\\1&a-4&0\\1&0&-1\end{pmatrix}$ leading minors равны −2, 7−2a, a−3. ND criterion даёт a<3. Совместно с PD condition A получаем $1<a<3$.

## 8. Completing squares and conic sections
**Completing the square** даёт ещё один путь analysis. Если $q=ax^2+2bxy+cy^2$ и a≠0, то $q=a(x+(b/a)y)^2+((ac-b^2)/a)y^2$.

Для $a>0$ оба coefficients positive ровно при determinant ac−b²>0, что совпадает с Sylvester's Criterion.

Для general conic $x^TAx+d^Tx+c=0$ orthogonal change сначала устраняет mixed terms. Затем translation устраняет linear terms в directions с nonzero eigenvalues.

При invertible A center равен $h=-A^{-1}d/2$. Замена x=h+Qy даёт equation по eigenvalue directions. При singular A remaining linear term вдоль zero eigenvalue может давать parabola. Degenerate cases нужно проверять отдельно.

## 9. Worked example — rotating an ellipse
Рассмотри $5x^2+2xy+5y^2=4$. Associated matrix $\begin{pmatrix}5&1\\1&5\end{pmatrix}$ имеет eigenvalues 6,4 и normalized eigenvectors $(1,1)/\sqrt2$, $(-1,1)/\sqrt2$.

Возьми $Q=\frac1{\sqrt2}\begin{pmatrix}1&-1\\1&1\end{pmatrix}$ и $(x,y)^T=Q(u,v)^T$. Получим $6u^2+4v^2=4$, то есть $u^2/(2/3)+v^2=1$.

Это ellipse с semiaxes $\sqrt{2/3}$ и 1 вдоль columns Q. Для sketch отметь center, principal axes и endpoints semiaxes. Просто назвать ellipse без coordinate change недостаточно для полной задачи.

## 10. Positive definiteness and Gram matrices
**Gram matrix** vectors columns A равна $G=A^TA$. Всегда $x^TGx=\|Ax\|^2\ge0$, поэтому G PSD.

G PD ровно тогда, когда columns A LI. Если A square singular, найдётся nonzero x с Ax=0, и $A^TA$ не PD.

PD symmetric matrix допускает **Cholesky factorization** $A=LL^T$ с lower triangular L и positive diagonal. Это полезный дополнительный критерий и связано с положительными pivots. Для PSD singular case ordinary positive-diagonal Cholesky уже требует изменения процедуры.

## 11. Singular values and the SVD theorem
Для любой real $m\times n$ matrix существует **singular value decomposition**, SVD, $A=U\Sigma V^T$. U orthogonal m×m, V orthogonal n×n, $\Sigma$ rectangular diagonal m×n с nonnegative diagonal entries.

**Singular values** принято упорядочивать $\sigma_1\ge\cdots\ge\sigma_p\ge0$, где $p=\min(m,n)$. Их squares — соответствующие nonzero eigenvalues $A^TA$, с дополнением zeros. Число strictly positive singular values равно rank A.

SVD существует и для rectangular, и для singular matrices. В complex case используется $A=U\Sigma V^*$ с unitary U,V.

## 12. Constructing an SVD step by step
Вычисли symmetric PSD matrix $A^TA$ и её orthonormal eigenbasis $v_1,\ldots,v_n$. Упорядочь eigenvalues по убыванию и возьми $\sigma_i=\sqrt{\lambda_i}$.

Для каждого positive $\sigma_i$ положи $u_i=Av_i/\sigma_i$. Эти vectors orthonormal, поскольку $u_i^Tu_j=v_i^TA^TAv_j/(\sigma_i\sigma_j)$.

При zero singular value нельзя делить на ноль. Дополни уже найденные u_i до orthonormal basis $\mathbb R^m$, при необходимости используя Null($A^T$). Согласуй порядок columns U,V с diagonal Σ.

Финальные проверки — $U^TU=I$, $V^TV=I$, $Av_i=\sigma_iu_i$ для positive singular values и $U\Sigma V^T=A$.

## 13. Worked example — a rectangular SVD
Возьми $A=\begin{pmatrix}3&0\\0&0\\4&0\end{pmatrix}$. Тогда $A^TA=\operatorname{diag}(25,0)$, поэтому V=$I_2$, singular values 5 и 0, rank 1.

Первый left singular vector $u_1=(3,0,4)^T/5$. Дополни его $u_2=(0,1,0)^T$ и $u_3=(-4,0,3)^T/5$.

Matrix U с этими columns orthogonal. Возьми $\Sigma=\begin{pmatrix}5&0\\0&0\\0&0\end{pmatrix}$. Произведение $U\Sigma V^T$ восстанавливает A.

Null(A) span(e2), Col(A) span(u1), Null($A^T$) span(u2,u3), Row(A) span(e1). Так SVD одновременно показывает все four fundamental subspaces.

## 14. Geometry, pseudoinverse and least squares
SVD описывает action как смену input orthonormal coordinates через $V^T$, scaling по singular directions через Σ и смену output coordinates через U. Unit sphere превращается в ellipsoid, возможно degenerate.

**Moore–Penrose pseudoinverse** задаётся $A^+=V\Sigma^+U^T$, где positive singular values заменяются reciprocals, zeros остаются zeros, shape Σ транспонируется.

$x^+=A^+b$ — minimum-norm least-squares solution. Все least-squares solutions имеют вид $x^++z$, $z\in\operatorname{Null}(A)$.

Для previous rectangular example и $b=(b_1,b_2,b_3)^T$ получаем $x^+=((3b_1+4b_3)/25,0)^T$. Fitted vector — orthogonal projection b на span((3,0,4)).

## 15. Norms, low-rank approximation and final checks
**Spectral norm** $\|A\|_2=\sigma_1$. **Frobenius norm** удовлетворяет $\|A\|_F^2=\sum_i\sigma_i^2$. Для invertible square A 2-norm condition number равен $\sigma_{\max}/\sigma_{\min}$.

**Truncated SVD** $A_k=\sum_{i=1}^k\sigma_iu_iv_i^T$ — best rank-at-most-k approximation в spectral и Frobenius norms. Errors равны $\|A-A_k\|_2=\sigma_{k+1}$ и $\|A-A_k\|_F^2=\sum_{i>k}\sigma_i^2$.

Это дополнительные полезные следствия SVD. Для basic course first priority — construction, dimensions, nonnegativity singular values и отличие от eigenvalues. Negative eigenvalues допустимы, negative singular values — нет.

SVD раздел написан по теме из course outline. Отдельной SVD lecture chapter среди 24 опубликованных notes нет.
