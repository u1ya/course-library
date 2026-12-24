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

