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

