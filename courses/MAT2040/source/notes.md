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

