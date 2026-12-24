# 00 · Final problem-solving map
Шпаргалка для подготовки по всем 14 темам MAT2040. Основные terms и theorem names даны на английском, пояснения на русском. Сначала выбери метод по условию, затем выпиши его assumptions. В конце разобраны все 11 задач из MAT2040_final_sample, датированного 20 December 2023. Этот sample используется как тренировочный вариант.

## Как выбрать метод
- **Solve Ax = b / number of solutions** → row reduction of $[A\mid b]$, consistency, pivots, free variables.
- **Basis / dimension / rank / nullity** → REF или RREF. Для Col(A) возьми pivot columns исходной A, для Row(A) — nonzero reduced rows, для Null(A) — homogeneous direction vectors.
- **Matrix of L in basis B** → columns $[L(b_j)]_B$ или $B^{-1}AB$.
- **Nearest point / best approximation / residual / fit data** → orthogonal projection, normal equations, либо QR.
- **Orthonormal basis / QR** → Gram–Schmidt, затем $R=Q^TA$.
- **Find eigenvalues / compute powers** → characteristic polynomial, eigenspaces, diagonalization. Сначала ищи structural eigenvectors.
- **Symmetric matrix** → real Spectral Theorem, orthonormal eigenbasis, $A=Q\Lambda Q^T$.
- **Quadratic form / positive definite** → associated symmetric matrix, eigenvalue test или Sylvester's Criterion.
- **A satisfies a polynomial identity** → примени identity к eigenvector. Для inverse через polynomial используй Cayley–Hamilton.
- **Square root / shift to positive definite** → преобразуй eigenvalues в spectral decomposition.
- **Rectangular diagonal decomposition / singular values** → SVD of A через $A^TA$.

## Что написать, чтобы решение было обосновано
**Computation task.** Назови метод, покажи ключевую matrix/equation, приведи результат и одну проверку. Например, в QR проверь $Q^TQ=I$ и $QR=A$.

**Proof task.** Начни с произвольного vector или spectral decomposition. Явно укажи, где используются $x\ne0$, symmetry, invertibility или linear independence. Заверши точным требуемым выводом.

**Parameter task.** Не дели на expression с параметром, пока не разобрал случай, когда она равна нулю.

## Notation
$A\in\mathbb R^{m\times n}$ действует $\mathbb R^n\to\mathbb R^m$. $r=\operatorname{rank}A$. $B=[b_1\ \cdots\ b_n]$ — basis matrix, если basis задан в standard coordinates. Для ordinary real inner product $\langle x,y\rangle=x^Ty$. В complex sections используется $\langle x,y\rangle=x^*y$.

# 01 · Linear Systems · REF · RREF
## Формулы и критерии
**Consistency:** $Ax=b$ consistent $\Longleftrightarrow\operatorname{rank}A=\operatorname{rank}[A\mid b]\Longleftrightarrow b\in\operatorname{Col}(A)$.

**Inconsistency:** в REF есть row $[0\ \cdots\ 0\mid c]$ с $c\ne0$. Это pivot в последнем column augmented matrix.

Для consistent system число free variables $n-r$. При $r=n$ solution unique. При $r<n$ решений бесконечно много над $\mathbb R$.

**Homogeneous system:** $Ax=0$ всегда consistent. Nontrivial solution существует $\Longleftrightarrow r<n$. Если $n>m$, nontrivial solution гарантировано.

**General solution:** $x=x_p+x_h$, где $Ax_p=b$, $Ax_h=0$. После выбора basis ядра $x=x_p+t_1v_1+\cdots+t_{n-r}v_{n-r}$.

## Row reduction
Допустимые ERO — $R_i\leftrightarrow R_j$, $R_i\gets cR_i$ с $c\ne0$, $R_i\gets R_i+cR_j$ при $i\ne j$.

**REF:** zero rows снизу, leading entries следующих rows строго правее, под ними zeros. **RREF:** дополнительно pivots равны 1 и единственные ненулевые entries своих columns. REF не unique, RREF unique.

Gaussian elimination даёт REF, затем back substitution. Gauss–Jordan elimination даёт RREF. Pivots ищи в coefficient columns отдельно от right-hand side.

## Proof sketch · all solutions are a translate of the kernel
Если $Ax=Ax_p=b$, то $A(x-x_p)=0$, поэтому $x-x_p\in\operatorname{Null}(A)$. Обратно, для любого $z\in\operatorname{Null}(A)$ имеем $A(x_p+z)=b$. Обе стороны включения доказаны.

## Parameter pattern
$x+y=1$, $2x+ay=b$ → row replacement даёт $(a-2)y=b-2$. При $a\ne2$ solution unique. При $a=2,b=2$ infinitely many. При $a=2,b\ne2$ no solution.

**Trap:** underdetermined не означает automatically consistent. Homogeneous system — consistent, а nonhomogeneous нужно проверить.

# 02 · Matrix Algebra
## Products and dimensions
$A_{m\times n}B_{n\times p}$ имеет size $m\times p$. $(AB)_{ij}=\sum_ka_{ik}b_{kj}$.

**Column interpretation:** $Ax=\sum_jx_ja_j$ и $AB=[Ab_1\ \cdots\ Ab_p]$.

**Column-row expansion:** $AB=\sum_ka_kr_k^T$, где a_k — columns A, r_k^T — rows B. **Outer product** $uv^T$ rank 1, если u,v nonzero.

$A(B+C)=AB+AC$, $(A+B)C=AC+BC$, $(AB)C=A(BC)$. В общем случае $AB\ne BA$. Из $AB=0$ не следует нулевой factor.

## Transpose and structure
$(AB)^T=B^TA^T$, $(A+B)^T=A^T+B^T$, $(A^T)^T=A$.

**Symmetric:** $A^T=A$. **Skew-symmetric:** $A^T=-A$, diagonal entries real skew-symmetric matrix равны 0.

$A=\frac{A+A^T}{2}+\frac{A-A^T}{2}$ — symmetric плюс skew-symmetric parts. $A^TA$ и $AA^T$ symmetric.

$DA$ для diagonal D масштабирует rows A. $AD$ масштабирует columns A. Произведение upper triangular matrices upper triangular, аналогично lower triangular.

## Blocks and powers
Для compatible partition $(AB)_{ij}^{\mathrm{block}}=\sum_kA_{ik}B_{kj}$ с сохранением порядка.

$A^0=I$, $A^rA^s=A^{r+s}$. $(A+B)^2=A^2+AB+BA+B^2$. Формула $(AB)^k=A^kB^k$ требует, например, commuting A,B.

**Trace:** $\operatorname{tr}(A+B)=\operatorname{tr}A+\operatorname{tr}B$, $\operatorname{tr}(AB)=\operatorname{tr}(BA)$ для совместимых rectangular products. Поэтому $\operatorname{tr}(S^{-1}AS)=\operatorname{tr}A$.

# 03 · Inverse · Elementary Matrices · LU
## Invertible Matrix Theorem
Для square $A\in\mathbb R^{n\times n}$ equivalent — invertible, RREF=$I_n$, rank=n, nullity=0, independent columns, columns spanning $\mathbb R^n$, unique solution $Ax=b$ для каждого b, $\det A\ne0$, 0 не eigenvalue.

**Inverse rules:** $(AB)^{-1}=B^{-1}A^{-1}$, $(A^T)^{-1}=(A^{-1})^T$, $(cA)^{-1}=c^{-1}A^{-1}$ при $c\ne0$.

$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$ при $ad-bc\ne0$.

$AX=B\Rightarrow X=A^{-1}B$. $XA=B\Rightarrow X=BA^{-1}$. Сторона умножения важна.

## Elementary matrices and inverse by elimination
Если E получена одной ERO из I, то EA делает ту же ERO над A. Последовательность $E_1,\ldots,E_k$ даёт $E_k\cdots E_1A$.

$[A\mid I]\sim[I\mid A^{-1}]$. Если слева нельзя получить I, A singular.

Inverse elementary operation — обратный swap, scaling $1/c$ вместо c, replacement с −c вместо c. Permutation matrix P удовлетворяет $P^{-1}=P^T$.

## LU and PLU algorithm
При elimination $R_i\gets R_i-m_{ij}R_j$ multiplier $m_{ij}$ записывается в $L_{ij}$. L unit lower triangular, U upper triangular.

Без swaps $A=LU$. Со swaps $PA=LU$, значит $A=P^TLU$.

Для $Ax=b$ реши **forward substitution** $Ly=Pb$, затем **back substitution** $Ux=y$.

Если поздно переставляешь rows, переставь и уже заполненные entries соответствующих rows L в предыдущих columns. Проверка — перемножь $LU$ и сравни с $PA$.

При nonsingular U выдели $D=\operatorname{diag}(u_{ii})$ и $\widehat U=D^{-1}U$. Получается $PA=LD\widehat U$, **LDU decomposition**.

## Proof sketch · inverse uniqueness
Если B и C обе inverses A, то $B=B(AC)=(BA)C=C$.

Для square A,B из $AB=I$ следует $BA=I$, поскольку оба factors имеют full rank. Для rectangular factors этот вывод в общем случае неверен.

# 04 · Span · Linear Independence
## Definitions and tests
$\operatorname{Span}(v_1,\ldots,v_k)=\{\sum_ic_iv_i\}$ — все linear combinations.

Поставь vectors columns в M. **Membership:** $b\in\operatorname{Span}(v_i)\Longleftrightarrow Mc=b$ consistent.

**Linear independence:** $\sum_ic_iv_i=0\Rightarrow c_i=0$ для всех i. Equivalent — $Mc=0$ имеет только trivial solution, pivot в каждом column M.

**Linear dependence:** достаточно одной nontrivial relation. Если $c_j\ne0$, вырази $v_j=-\sum_{i\ne j}(c_i/c_j)v_i$. Удаление этого redundant vector не меняет span.

## Быстрые выводы
Набор с zero vector LD. Более n vectors в $\mathbb R^n$ LD. Два nonzero vectors LD ровно тогда, когда proportional.

У трёх и более vectors отсутствие pairwise proportionality недостаточно для LI. Например, $e_1,e_2,e_1+e_2$ dependent.

Чтобы добавить vector к LI set, проверь, что он не лежит в прежнем span.

## Proof template · independence
“Suppose $c_1v_1+\cdots+c_kv_k=0$.” Дальше реши homogeneous equations или возьми подходящие inner products. Если все coefficients zero, conclude LI.

Для равенства spans покажи оба включения, выразив generators одного span через generators другого. Для равенства subspaces достаточно inclusion и equal finite dimensions.

# 05 · Vector Spaces · Subspaces · Basis
## Vector space axioms
Closure under addition и scalar multiplication. Addition commutative и associative, существует zero vector и additive inverses. Scalar multiplication удовлетворяет $a(bu)=(ab)u$, $1u=u$, $a(u+v)=au+av$, $(a+b)u=au+bu$.

Следствия — zero и additive inverse unique, $0u=0_V$, $a0_V=0_V$, $(-1)u=-u$.

Если operations unusual, используй их определения. В $\mathbb R_{>0}$ с $u\oplus v=uv$, $a\odot u=u^a$ zero vector равен 1, additive inverse u равен $1/u$.

## Subspace Test
Для $W\subseteq V$ достаточно $0_V\in W$ и closure $au+bv\in W$ для любых $u,v\in W$ и scalars a,b.

**Proof template:** take arbitrary u,v∈W, verify the defining equation for au+bv, then conclude W is a subspace. Для counterexample достаточно отсутствия zero или нарушения одной closure property.

Intersection subspaces всегда subspace. $U+W=\{u+w\}$ subspace. Union $U\cup W$ subspace ровно тогда, когда одно из subspaces содержится в другом.

## Basis and dimension
**Basis** = LI spanning set. Любой vector имеет unique coordinates в ordered basis.

В n-dimensional space n vectors образуют basis, если доказана LI или spanning. LI set можно extend to a basis, finite spanning set можно reduce to a basis.

$\dim P_n=n+1$, $\dim\mathbb R^{m\times n}=mn$, symmetric n×n matrices имеют dimension $n(n+1)/2$, skew-symmetric real matrices — $n(n-1)/2$.

$\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$.

**Direct sum** $V=U\oplus W$ означает $V=U+W$ и $U\cap W=\{0\}$, equivalent unique decomposition v=u+w.

## Coordinates and unique representation
При $B=(b_1,\ldots,b_n)$ equation $v=\sum_ic_ib_i$ определяет $[v]_B=(c_i)^T$. Если basis matrix square, $v=B[v]_B$, $[v]_B=B^{-1}v$.

Proof uniqueness — вычти два разложения и примени LI basis vectors.

**Trap:** $P_n$ означает degree at most n, включая zero polynomial. Degree exactly n не vector space.

# 06 · Four Fundamental Spaces · Rank · Change of Basis
## Spaces and dimensions
Для $A\in\mathbb R^{m\times n}$ и rank r имеем следующие pairs.

- $\operatorname{Col}(A)\subseteq\mathbb R^m$, dimension r.
- $\operatorname{Row}(A)\subseteq\mathbb R^n$, dimension r.
- $\operatorname{Null}(A)\subseteq\mathbb R^n$, dimension n−r.
- $\operatorname{Null}(A^T)\subseteq\mathbb R^m$, dimension m−r.

**Rank–Nullity Theorem:** $\operatorname{rank}A+\operatorname{nullity}A=n$. $\operatorname{rank}A=\operatorname{rank}A^T\le\min(m,n)$.

## Basis algorithm
**Col(A):** pivot column indices из REF, сами columns из original A.

**Row(A):** nonzero rows REF. **Null(A):** direction vectors homogeneous solution. **Left null space:** реши $A^Ty=0$.

Row operations сохраняют row space, null space, rank и column dependence relations. Сам column space может измениться.

## Rank facts
$\operatorname{rank}(AB)\le\min(\operatorname{rank}A,\operatorname{rank}B)$.

$\operatorname{rank}(A+B)\le\operatorname{rank}A+\operatorname{rank}B$. Multiplication на invertible matrix слева или справа сохраняет rank.

Над $\mathbb R$ $\operatorname{Null}(A^TA)=\operatorname{Null}(A)$, поэтому $\operatorname{rank}(A^TA)=\operatorname{rank}A$.

**Proof:** $A^TAx=0\Rightarrow0=x^TA^TAx=\|Ax\|^2\Rightarrow Ax=0$. Обратное немедленно. В complex case используй $A^*A$.

## Transition matrix
$[v]_C=P_{C\leftarrow B}[v]_B$, где columns $P_{C\leftarrow B}$ равны $[b_j]_C$.

Для square basis matrices $P_{C\leftarrow B}=C^{-1}B$. Inverse transition меняет направление, $P_{B\leftarrow C}=P_{C\leftarrow B}^{-1}$.

**Full column rank** → unique solution для consistent Ax=b. **Full row rank** → solution exists для каждого b. Одновременно оба условия для same-sized square matrix дают invertibility.

# 07 · Determinants · Cofactors · Adjugate
## Core identities
$\det(AB)=\det A\det B$, $\det A^T=\det A$, $\det(A^{-1})=1/\det A$, $\det(cA)=c^n\det A$ для n×n A.

Triangular determinant — product diagonal entries. Block triangular determinant — product determinants diagonal square blocks.

Row swap меняет sign. Scaling одной row на c умножает determinant на c. Row replacement не меняет determinant. Следи за scalings при elimination.

Determinant linear по одной выбранной row/column при фиксированных остальных, но в общем $\det(A+B)\ne\det A+\det B$.

## Cofactor expansion and Leibniz Formula
Minor $M_{ij}$ — determinant после удаления row i и column j. Cofactor $C_{ij}=(-1)^{i+j}M_{ij}$.

$\det A=\sum_ja_{ij}C_{ij}=\sum_ia_{ij}C_{ij}$ — expansion по фиксированной row i или column j. Выбирай максимум zeros.

$\det A=\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)\prod_ia_{i,\sigma(i)}$. Sign permutation равен $(-1)^{\text{number of inversions}}$.

Zero row, equal/proportional rows или general dependence дают determinant 0.

## Adjugate and Cramer's Rule
$\operatorname{adj}A=(C_{ij})^T$, $A\operatorname{adj}A=(\det A)I$.

Для n≥2 также $\det(\operatorname{adj}A)=(\det A)^{n-1}$. В частности, если A invertible, adj(A) invertible. Для 2×2 adj(A) получается обменом diagonal entries и сменой signs off-diagonal entries.

Если $\det A\ne0$, то $A^{-1}=\operatorname{adj}A/\det A$ и $x_j=\det A_j(b)/\det A$, где column j заменена b.

**Proof adjugate identity:** diagonal entry product — обычное cofactor expansion. Off-diagonal entry — determinant matrix с двумя equal rows, поэтому 0.

## Structural shortcut · constant diagonal and off-diagonal entries
Для n×n matrix с diagonal a и off-diagonal b имеем $A=(a-b)I+bJ$, где $J=\mathbf1\mathbf1^T$.

$\mathbf1$ eigenvector с eigenvalue $a+(n-1)b$. На $\mathbf1^\perp$ eigenvalue a−b, multiplicity n−1.

$\det A=(a-b)^{n-1}(a+(n-1)b)$. Это shortcut для sample Q1. При n=3,a=1 determinant $(1-b)^2(1+2b)$.

# 08 · Linear Transformations · Kernel · Range
## Linearity and standard matrix
$L(\alpha u+\beta v)=\alpha L(u)+\beta L(v)$ для всех inputs и scalars. Для $L(x)=Ax$ это follows distributivity matrix multiplication.

Standard matrix $A=[L(e_1)\ \cdots\ L(e_n)]$, shape dimension(codomain) × dimension(domain).

$L(0)=0$ необходимо, но недостаточно. Translation $Ax+b$ при b≠0 не linear. Differentiation, integration, evaluation и transpose linear с подходящими spaces.

## Kernel and range
$\ker L=\{v\mid L(v)=0\}$, $\operatorname{Range}L=L(V)$. Оба subspaces своих ambient spaces.

Для matrix map kernel=Null(A), range=Col(A). **Injective** $\Longleftrightarrow\ker L=\{0\}$. **Surjective** $\Longleftrightarrow\operatorname{Range}L=W$.

**Rank-nullity:** $\dim V=\dim\ker L+\dim\operatorname{Range}L$. При equal finite domain/codomain dimensions injectivity equivalent surjectivity.

## Proof templates
**Kernel is a subspace:** L(0)=0 и $L(\alpha u+\beta v)=0$ для kernel vectors.

**Injectivity:** если $L(u)=L(v)$, то $L(u-v)=0$, следовательно u=v при trivial kernel. Обратно, injectivity сравнивает любой kernel vector с zero.

**Range:** если V=Span(b_i), то Range(L)=Span(L(b_i)). Это сразу даёт algorithm basis image.

# 09 · Matrix Representation · Similarity
## Matrix relative to ordered bases
$[L(v)]_C=[L]_{C\leftarrow B}[v]_B$. Column j representation matrix равен $[L(b_j)]_C$.

Если A standard matrix и B,C square basis matrices, то $[L]_{C\leftarrow B}=C^{-1}AB$.

Для same basis E на input/output $[L]_E=E^{-1}AE$. Это sample Q2. Проверка без inverse — $AE=E[L]_E$.

## Composition and change of coordinates
$[S\circ T]_{D\leftarrow B}=[S]_{D\leftarrow C}[T]_{C\leftarrow B}$. Intermediate basis должна совпадать.

Если $P=P_{C\leftarrow B}$, то matrix operator в новом basis $A_C=PA_BP^{-1}$.

**Similar matrices:** $B=S^{-1}AS$. Сохраняются determinant, trace, rank, characteristic polynomial, eigenvalues и geometric multiplicities.

**Proof characteristic polynomial:** $B-tI=S^{-1}(A-tI)S$, поэтому determinants equal.

## Traps
Row equivalence не similarity. Нельзя считать eigenvalues по diagonal REF. Одинаковые eigenvalues не гарантируют similarity или diagonalizability.

Для matrix representation покажи, что basis применяется и domain, и codomain. Записывай coordinates outputs в требуемом basis, а не автоматически в standard basis.

# 10 · Inner Products · Orthogonality
## Inner product axioms and norms
Для real space inner product symmetric, linear в каждом argument и positive definite — $\langle x,x\rangle\ge0$, equality iff x=0.

$\|x\|=\sqrt{\langle x,x\rangle}$, $d(x,y)=\|x-y\|$, $\cos\theta=\langle x,y\rangle/(\|x\|\|y\|)$ для nonzero vectors.

На $\mathbb R^n$ standard inner product $x^Ty$. На matrices Frobenius product $\operatorname{tr}(A^TB)$. На $C[a,b]$ с a<b часто $\int_a^bfg$. В polynomial tasks используй именно inner product из условия.

Weighted inner product $x^TWy$ требует real symmetric positive definite W. В complex case conjugation обязательно, иначе nonzero vector может иметь zero self-product.

**Cauchy–Schwarz:** $|\langle x,y\rangle|\le\|x\|\|y\|$, equality iff x,y LD. **Triangle inequality:** $\|x+y\|\le\|x\|+\|y\|$.

## Orthogonal sets and complements
$x\perp y\Longleftrightarrow\langle x,y\rangle=0$. Тогда $\|x+y\|^2=\|x\|^2+\|y\|^2$.

Nonzero pairwise orthogonal vectors LI. Orthonormal означает additionally unit norms.

Для orthonormal basis q_i имеем $x=\sum_i\langle x,q_i\rangle q_i$ и **Parseval's identity** $\|x\|^2=\sum_i|\langle x,q_i\rangle|^2$. Для orthogonal unnormalized basis coefficient равен $\langle x,u_i\rangle/\|u_i\|^2$.

$W^\perp=\{v\mid\langle v,w\rangle=0\ \forall w\in W\}$. Для finite-dimensional V имеем $V=W\oplus W^\perp$, $\dim W+\dim W^\perp=\dim V$, $(W^\perp)^\perp=W$.

Если $W=\operatorname{Col}(B)$ в Euclidean space, то $W^\perp=\operatorname{Null}(B^T)$. Решай homogeneous system по transpose generators.

## Fundamental Subspace Theorem
$\operatorname{Null}(A)=\operatorname{Row}(A)^\perp$, $\operatorname{Null}(A^T)=\operatorname{Col}(A)^\perp$.

Поэтому $\mathbb R^n=\operatorname{Row}(A)\oplus\operatorname{Null}(A)$ и $\mathbb R^m=\operatorname{Col}(A)\oplus\operatorname{Null}(A^T)$.

**Proof:** Ax=0 означает нулевые dot products x со всеми rows. Это equivalent orthogonality их span.

## Short proofs to reproduce
**Orthogonal set is LI:** из $\sum_ic_iu_i=0$ возьми inner product с u_j, получишь $c_j\|u_j\|^2=0$. Nonzero u_j implies c_j=0.

**Cauchy–Schwarz:** для y≠0 возьми $z=x-\frac{\langle x,y\rangle}{\|y\|^2}y$. Неотрицательность $\|z\|^2$ даёт inequality. При y=0 результат trivial.

**Pythagoras:** раскрой $\langle x+y,x+y\rangle$ и обнули mixed terms.

# 11 · Projection · Least Squares · Regression
## Projection formulas
На nonzero direction u имеем $\operatorname{proj}_u b=\frac{\langle b,u\rangle}{\langle u,u\rangle}u$.

На span orthonormal set q_i имеем $p=\sum_i\langle b,q_i\rangle q_i$. В real matrix form $p=QQ^Tb$, $P=QQ^T$.

Для full-column-rank B имеем $P=B(B^TB)^{-1}B^T$, $p=Pb$. Ordinary inverse здесь требует независимых columns B.

Residual $r=b-p$ принадлежит $W^\perp$, а p∈W. **Nearest-point property:** $\|b-w\|^2=\|r\|^2+\|p-w\|^2$ для любого w∈W, поэтому p unique best approximation.

## Projection matrix identities
Для orthogonal projector $P^T=P$ и $P^2=P$. Его range W, kernel $W^\perp$. $I-P$ — orthogonal projector на complement.

**Sample Q3(b) proof:** $P^2=B(B^TB)^{-1}(B^TB)(B^TB)^{-1}B^T=P$. Тогда $(I-P)^2=I-2P+P^2=I-P$.

Idempotence без symmetry означает general projection, которая может быть oblique.

Square Q **orthogonal** iff $Q^TQ=I$ iff $Q^{-1}=Q^T$. Она сохраняет inner products и norms, $\det Q=\pm1$. У tall semi-orthogonal Q identity верна для $Q^TQ$, а $QQ^T$ является projector.

## Distances to lines and planes
Для affine line $a+tu$, u≠0, nearest point to b равна $p=a+\frac{u^T(b-a)}{u^Tu}u$, distance $\|b-p\|$.

Для affine plane $n^Tx=d$, n≠0, nearest point $p=b-\frac{n^Tb-d}{\|n\|^2}n$, distance $|n^Tb-d|/\|n\|$.

## Normal equations
Для least-squares problem $\min_x\|b-Ax\|^2$ необходимо и достаточно $A^T(b-A\hat x)=0$.

**Normal equations:** $A^TA\hat x=A^Tb$. Они always consistent над $\mathbb R$.

Если rank(A)=n, то $A^TA$ invertible и $\hat x=(A^TA)^{-1}A^Tb$. Fitted vector $p=A\hat x=Pb$.

При dependent columns fitted vector p unique, coefficients могут быть не unique. Все minimizers — $\hat x_0+\operatorname{Null}(A)$.

## Line fitting algorithm
Для model $y=c_0+c_1x$ используй design matrix rows $(1,x_i)$ и data column $(y_i)$.

Normal equations — $\begin{pmatrix}N&\sum x_i\\\sum x_i&\sum x_i^2\end{pmatrix}\begin{pmatrix}c_0\\c_1\end{pmatrix}=\begin{pmatrix}\sum y_i\\\sum x_iy_i\end{pmatrix}$.

Если x_i не все equal, $c_1=\frac{N\sum x_iy_i-(\sum x_i)(\sum y_i)}{N\sum x_i^2-(\sum x_i)^2}$, $c_0=\bar y-c_1\bar x$.

Для model через origin $y=c_1x$ intercept column отсутствует, и $c_1=\sum x_iy_i/\sum x_i^2$ при nonzero design column.

## Verification and general function spaces
Проверь $A^Tr=0$. В regression с intercept получаем $\sum r_i=0$ и $\sum x_ir_i=0$. **SSE** равна $\|r\|^2$.

Для function approximation в basis f_i normal equations используют Gram matrix $G_{ij}=\langle f_i,f_j\rangle$ и right-hand side $\langle f_i,g\rangle$. В orthogonal basis coefficients вычисляются отдельно.

# 12 · Gram–Schmidt · QR · Eigenvalues
## Gram–Schmidt algorithm
Для LI a_j положи $u_1=a_1$, $q_1=u_1/\|u_1\|$.

Для j≥2 — $u_j=a_j-\sum_{i<j}\langle a_j,q_i\rangle q_i$, $q_j=u_j/\|u_j\|$.

Если используешь unnormalized orthogonal u_i, projection term равен $\langle a_j,u_i\rangle u_i/\|u_i\|^2$.

Zero residual означает dependence. В dependent list пропусти такой vector, если нужен basis span. Нормировать zero нельзя.

## QR decomposition and checks
Для m≥n и full column rank $A=QR$, где $Q\in\mathbb R^{m\times n}$, $Q^TQ=I_n$, $R\in\mathbb R^{n\times n}$ upper triangular.

$r_{ij}=q_i^Ta_j$ при i≤j, $r_{jj}=\|u_j\|>0$, zeros ниже diagonal. Самая удобная итоговая formula $R=Q^TA$.

**Checks:** norms q_i=1, pairwise dot products 0, $QR=A$. Tall Q в общем не удовлетворяет $QQ^T=I_m$.

Через QR least-squares solution найдётся из $R\hat x=Q^Tb$ back substitution, а projection $p=QQ^Tb$.

## Eigenvalues and characteristic polynomial
$Av=\lambda v$, $v\ne0$. Eigenspace $E_\lambda=\operatorname{Null}(A-\lambda I)$, включая zero vector.

В sample convention $p_A(t)=\det(A-tI)$. Можно использовать $\det(tI-A)$, но знак leading coefficient будет другой. Roots одинаковы.

Алгоритм — найди roots, затем basis каждого kernel $A-\lambda I$. Row reduce именно $A-\lambda I$, а не A для поиска eigenvalues.

Для triangular A eigenvalues равны diagonal entries. С multiplicities $\sum_i\lambda_i=\operatorname{tr}A$, $\prod_i\lambda_i=\det A$.

## Structural shortcuts
Constant row sum s → $A\mathbf1=s\mathbf1$, поэтому s eigenvalue. k LI solutions Ax=0 → dimension E0≥k.

Если Av=λv, то $A^kv=\lambda^kv$, $p(A)v=p(\lambda)v$. Для invertible A eigenvalue inverse равен $1/\lambda$.

Если $A^2=A$, eigenvalues в {0,1}. Если $A^k=0$, все eigenvalues zero. Если $A^3=A$, eigenvalues в {−1,0,1}.

A и $A^T$ имеют equal spectra, но eigenvectors в общем различаются.

## Proof · distinct eigenvalues give independence
Для двух vectors из $c_1v_1+c_2v_2=0$ примени A и вычти $\lambda_2$ исходного равенства. Получишь $c_1(\lambda_1-\lambda_2)v_1=0$, значит c1=0, затем c2=0.

Для большего набора используй induction или shortest nontrivial dependence relation с тем же elimination одного eigenvalue.

# 13 · Diagonalization · Spectral Theorem · Complex Matrices
## Diagonalization criteria
$A=X\Lambda X^{-1}\Longleftrightarrow AX=X\Lambda$. Columns X — n LI eigenvectors, diagonal entries Λ — matching eigenvalues.

**Algebraic multiplicity** AM — кратность root characteristic polynomial. **Geometric multiplicity** GM=$\dim E_\lambda$. Всегда $1\le GM\le AM$.

Diagonalizable над выбранным field iff polynomial splits и GM=AM для каждого eigenvalue. n distinct eigenvalues — sufficient, repeated eigenvalues сами по себе не препятствие.

**Defective example:** $\begin{pmatrix}2&1\\0&2\end{pmatrix}$ имеет AM=2, GM=1 и не diagonalizable.

## Powers and matrix polynomials
$A^k=X\Lambda^kX^{-1}$, $f(A)=Xf(\Lambda)X^{-1}$ для polynomial f.

При initial vector $x=\sum_ic_iv_i$ получаем $A^kx=\sum_ic_i\lambda_i^kv_i$. При repeated eigenvalues нужен полный eigenbasis.

На практике проверяй $AX=X\Lambda$, это проще вычисления inverse и обратного произведения.

## Real Spectral Theorem
Real symmetric A iff существует orthogonal Q с $A=Q\Lambda Q^T$, Λ real diagonal. Тогда $Q^{-1}=Q^T$.

Eigenvectors different eigenvalues orthogonal. Для repeated eigenvalue найди basis eigenspace и orthonormalize внутри него.

**Proof orthogonality:** $\lambda u^Tv=(Au)^Tv=u^TAv=\mu u^Tv$, поэтому при λ≠μ имеем u^Tv=0.

**Spectral projectors:** $A=\sum_i\lambda_iq_iq_i^T$, $A^k=\sum_i\lambda_i^kq_iq_i^T$. При repeated λ можно объединять q_iq_i^T в projector всего eigenspace.

## Complex conventions
$A^*=\overline A^T$, $\langle x,y\rangle=x^*y$, $\|x\|^2=x^*x=\sum_i|x_i|^2$.

**Hermitian:** $A^*=A$. **Unitary:** $U^*U=I$, $U^{-1}=U^*$. **Normal:** $A^*A=AA^*$.

Hermitian A has real eigenvalues и unitary spectral decomposition $A=U\Lambda U^*$. General complex normal matrices unitarily diagonalizable.

Для Hermitian eigenpair $\lambda=(v^*Av)/(v^*v)\in\mathbb R$. Для unitary eigenpair $|\lambda|=1$, потому что norm сохраняется.

**Trap:** real nonsymmetric matrix может иметь complex eigenvalues. Real upper triangular orthogonal similarity существует не всегда. General real Schur form допускает 2×2 blocks.

# 14 · Quadratic Forms · Definiteness · SVD
## Associated symmetric matrix
В $q(x)=x^TAx$ coefficients $x_i^2$ равны a_ii, coefficients $x_ix_j$ равны $2a_{ij}$ при symmetric A.

Для arbitrary B форма зависит только от symmetric part $(B+B^T)/2$.

Orthogonal change $x=Qy$ при $A=Q\Lambda Q^T$ даёт $q(x)=\sum_i\lambda_iy_i^2$. Columns Q — principal axes.

## Definiteness tests
Для symmetric A — PD iff all eigenvalues >0, PSD iff all eigenvalues ≥0, ND iff all <0, NSD iff all ≤0, indefinite iff есть оба strict signs.

**Sylvester's Criterion:** PD iff leading principal minors $\Delta_k>0$ для всех k. ND iff $(-1)^k\Delta_k>0$.

PSD требует nonnegative **all principal minors**, а не только leading. Для NSD нужен sign $(-1)^{|S|}\det A_S\ge0$ для каждого principal index set S.

Positive determinant или positive diagonal отдельно не доказывают PD. Для $\begin{pmatrix}a&b\\b&c\end{pmatrix}$ PD iff $a>0$, $ac-b^2>0$.

## Proof patterns for quadratic forms
**Eigenvalue test:** spectral theorem превращает q в $\sum_i\lambda_iy_i^2$. Для necessity подставь eigenvectors.

**Principal submatrix of PD is PD:** дополни меньший nonzero vector zeros и примени positivity A.

**Gram matrix:** $x^TA^TAx=\|Ax\|^2\ge0$. Поэтому $A^TA$ PSD и PD iff columns A LI.

**Complete squares:** $ax^2+2bxy+cy^2=a(x+(b/a)y)^2+((ac-b^2)/a)y^2$ при a≠0.

## Conic sections
Для $x^TAx+d^Tx+c=0$ сначала diagonalize symmetric A orthogonally, затем complete squares для linear terms.

При invertible A center $h=-A^{-1}d/2$. Замена x=h+Qy даёт $\sum_i\lambda_iy_i^2+c-\frac14d^TA^{-1}d=0$.

Same signs eigenvalues обычно ведут к ellipse/empty/degenerate case в зависимости от right-hand side. Opposite signs — hyperbola или intersecting lines. Zero eigenvalue с remaining linear term по нему — parabola. Для sketch нужны center/vertex, axes, scales и правильный sign.

## Singular Value Decomposition
Для любой real $A\in\mathbb R^{m\times n}$ существует $A=U\Sigma V^T$, U,V orthogonal, Σ rectangular diagonal nonnegative.

Singular values $\sigma_i=\sqrt{\lambda_i(A^TA)}$ в matching positive directions, по убыванию. Число positive σ_i равно rank A. У $A^TA$ дополнительно n−r zero eigenvalues.

**Construction:** orthonormal eigenvectors v_i of $A^TA$ → $\sigma_i=\sqrt{\lambda_i}$ → $u_i=Av_i/\sigma_i$ для positive σ_i → orthonormal completion для U,V → check $U\Sigma V^T=A$.

Не дели на zero singular value. Negative eigenvalues A возможны, singular values никогда negative.

## SVD consequences
Reduced rank-r form — $A=U_r\Sigma_rV_r^T=\sum_{i=1}^r\sigma_iu_iv_i^T$.

Col(A)=Span(u1,…,ur), Row(A)=Span(v1,…,vr), Null(A)=Span оставшихся v_i, Null($A^T$)=Span оставшихся u_i.

Pseudoinverse $A^+=V\Sigma^+U^T$, где positive σ_i заменены reciprocals. $A^+b$ — minimum-norm least-squares solution.

$\|A\|_2=\sigma_1$, $\|A\|_F^2=\sum_i\sigma_i^2$. Для invertible A condition number $\kappa_2(A)=\sigma_{\max}/\sigma_{\min}$.

SVD включена по программе MAT2040. Отдельной SVD chapter среди опубликованных lecture notes нет.

# 15 · Proof Toolkit for the Final
## Polynomial identity applied to an eigenvector
Если $f(A)=0$ и Av=λv, v≠0, то $0=f(A)v=f(\lambda)v$, поэтому $f(\lambda)=0$.

English answer skeleton — “Let v be a nonzero eigenvector corresponding to λ. Applying the matrix identity to v gives f(λ)v=0. Since v is nonzero, f(λ)=0.”

Важно — обратное рассуждение «f обращается в ноль на всех eigenvalues, значит f(A)=0» требует diagonalizability либо другого обоснования. Для defective matrix один только набор roots недостаточен.

## Cayley–Hamilton via diagonalization
Пусть $A=X\Lambda X^{-1}$ и $p_A(t)=\det(A-tI)$. Для каждого eigenvalue $\lambda_i$ имеем $p_A(\lambda_i)=0$.

Поэтому $p_A(A)=Xp_A(\Lambda)X^{-1}=X0X^{-1}=0$.

**Cayley–Hamilton Theorem** верна и без diagonalizability, но этот proof использует assumption, явно данное в sample Q9.

## Inverse from the characteristic polynomial
Если $p_A(t)=(-1)^nt^n+\sum_{k=0}^{n-1}a_kt^k$, то $a_0=\det A$.

При $a_0\ne0$ identity $(-1)^nA^n+\sum_{k=1}^{n-1}a_kA^k+a_0I=0$ после умножения на $A^{-1}$ даёт

$A^{-1}=-\frac1{a_0}\left[(-1)^nA^{n-1}+\sum_{k=1}^{n-1}a_kA^{k-1}\right]$.

Для 2×2 это $A^{-1}=(\operatorname{tr}(A)I-A)/\det A$. Для 3×3 учитывай leading sign −1 при convention $\det(A-tI)$.

## Positive definite square root
Если $A=A^T$ и A PD, spectral theorem даёт $A=Q\operatorname{diag}(\lambda_i)Q^T$ с $\lambda_i>0$.

Определи $B=Q\operatorname{diag}(\sqrt{\lambda_i})Q^T$. Тогда B symmetric, $B^2=A$ и для nonzero x

$x^TBx=\sum_i\sqrt{\lambda_i}(q_i^Tx)^2>0$.

Последняя strict inequality следует из invertibility Q — не все q_i^Tx нули. Значит B PD. Для PSD A аналогично строится PSD square root.

## Spectral shift to positive definite
Если symmetric A имеет minimum eigenvalue λ_min, то $tI+A=Q\operatorname{diag}(t+\lambda_i)Q^T$.

PD equivalent $t>-\lambda_{\min}$. Можно выбрать $t_0=-\lambda_{\min}$, и для любого t>t0 все eigenvalues positive.

Не утверждай, что t0 positive. Например, если A уже PD, threshold может быть negative.

## Sum of eigenvectors of different eigenvalues
Пусть $Av_1=\lambda_1v_1$, $Av_2=\lambda_2v_2$, λ1≠λ2. Эти vectors LI, поэтому v1+v2≠0.

Если $A(v_1+v_2)=\mu(v_1+v_2)$, то $(\lambda_1-\mu)v_1+(\lambda_2-\mu)v_2=0$.

LI forces μ=λ1 и μ=λ2, contradiction. Значит сумма не eigenvector.

## Closest point proof using orthogonality
Пусть p∈W и r=b−p∈$W^\perp$. Для любого w∈W имеем b−w=r+(p−w), orthogonal sum.

$\|b-w\|^2=\|r\|^2+\|p-w\|^2\ge\|r\|^2$, equality iff w=p. Это одновременно existence criterion и uniqueness nearest point.

## Reusable proof openings
- **Subspace** — “Let u,v∈W and α,β∈R. Then … Therefore αu+βv∈W. Also 0∈W.”
- **Linearity** — “For arbitrary u,v and scalars α,β, L(αu+βv)=…=αL(u)+βL(v).”
- **Independence** — “Suppose Σc_i v_i=0. … Thus every c_i is zero.”
- **Spectral theorem application** — “Since A is real symmetric, there exists an orthogonal Q such that A=QΛQᵀ.”
- **Positive definiteness** — “For every nonzero x, let y=Qᵀx. Then y≠0 and xᵀAx=Σλ_i y_i²>0.”
- **Contradiction** — “Suppose the contrary. … This contradicts …”

## Common false shortcuts
Не заменяй proof одним названием theorem, если задача просит show. Не сокращай matrices без invertibility. Не применяй inverse Gram matrix без full column rank. Не смешивай ordinary transpose и conjugate transpose. Не считай один positive determinant proof positive definiteness.

# 16 · Sample Final · Complete Worked Solutions
Разбор MAT2040 Linear Algebra Final Exam, 20 December 2023. В sample 11 задач на 100 points. Здесь показан ход решения, который можно воспроизвести на похожих задачах. Нумерация соответствует исходному PDF.

## Q1 · Determinant with a parameter · 8 points
$A=\begin{pmatrix}1&b&b\\b&1&b\\b&b&1\end{pmatrix}$.

**Method 1 — structural eigenvalues.** Запиши $A=(1-b)I+bJ$. Vector $\mathbf1=(1,1,1)^T$ имеет eigenvalue 1+2b. На plane $x_1+x_2+x_3=0$ eigenvalue 1−b, multiplicity 2.

Поэтому $\det A=(1-b)^2(1+2b)=1-3b^2+2b^3$.

**Method 2 — cofactor expansion.** $\det A=(1-b^2)-b(b-b^2)+b(b^2-b)=1-3b^2+2b^3$.

A singular iff determinant 0, то есть **b=1 или b=−1/2**. Не дели на 1−b при вычислении, иначе можно потерять один singular case.

## Q2 · Linearity and representation in E · 10 points
$L(x)=Ax$, где $A=\begin{pmatrix}1&-2&0\\3&0&4\\2&5&-1\end{pmatrix}$.

Для arbitrary u,v и α,β получаем $L(\alpha u+\beta v)=A(\alpha u+\beta v)=\alpha Au+\beta Av=\alpha L(u)+\beta L(v)$. Значит L linear.

Basis matrix $E=\begin{pmatrix}1&1&1\\0&1&1\\0&0&1\end{pmatrix}$, inverse $E^{-1}=\begin{pmatrix}1&-1&0\\0&1&-1\\0&0&1\end{pmatrix}$.

Matrix representation в E на обеих сторонах равна **$[L]_E=E^{-1}AE=\begin{pmatrix}-2&-4&-8\\1&-4&1\\2&7&6\end{pmatrix}$**.

Проверка по columns. $L(w_1)=(1,3,2)^T$, его E-coordinates (−2,1,2). $L(w_2)=(-1,3,7)^T$, coordinates (−4,−4,7). $L(w_3)=(-1,7,6)^T$, coordinates (−8,1,6). Именно эти coordinates стоят в columns результата.

## Q3(a) · Least-squares line · 6 points
Data — (0,2), (1,3), (2,3), (3,4). Model $y=c_0+c_1x$.

$D=\begin{pmatrix}1&0\\1&1\\1&2\\1&3\end{pmatrix}$, $y=(2,3,3,4)^T$. Sums N=4, Σx=6, Σx²=14, Σy=12, Σxy=21.

Normal equations $\begin{pmatrix}4&6\\6&14\end{pmatrix}\begin{pmatrix}c_0\\c_1\end{pmatrix}=\begin{pmatrix}12\\21\end{pmatrix}$.

Из первой equation $c_0=3-\frac32c_1$. Подстановка во вторую даёт $18-9c_1+14c_1=21$, значит **$c_1=3/5$ и $c_0=21/10$**.

Fitted line $y=2.1+0.6x$. Residual $r=(-1/10,3/10,-3/10,1/10)^T$. Проверка — Σr=0, Σxr=0. SSE=1/5.

## Q3(b) · Projection and the complementary projector · 8 points
Assumption rank(A)=n означает full column rank, поэтому $A^TA$ invertible.

Least-squares solution $\hat x=(A^TA)^{-1}A^Tb$. Projection **$p=A\hat x=A(A^TA)^{-1}A^Tb$**.

Обозначим $P=A(A^TA)^{-1}A^T$. Тогда $P^2=A(A^TA)^{-1}A^TA(A^TA)^{-1}A^T=P$.

Следовательно, **$(I_m-P)^2=I_m-2P+P^2=I_m-P$**. Дополнительно $P^T=P$, поэтому P и I−P orthogonal projectors на Col(A) и Null($A^T$) соответственно.

## Q4 · Gram–Schmidt and reduced QR · 14 points
Columns исходной matrix — $a_1=(1,1,1,1)^T$, $a_2=(1,0,1,0)^T$, $a_3=(-1,2,0,1)^T$.

Первый шаг $u_1=a_1$, $\|u_1\|=2$, поэтому $q_1=(1,1,1,1)^T/2$.

Второй шаг $r_{12}=q_1^Ta_2=1$. Residual $u_2=a_2-q_1=(1,-1,1,-1)^T/2$, norm 1. Значит $q_2=u_2$.

Третий шаг $r_{13}=q_1^Ta_3=1$, $r_{23}=q_2^Ta_3=-2$. Residual $u_3=a_3-q_1+2q_2=(-1,1,1,-1)^T/2$, norm 1. Поэтому $q_3=u_3$.

Ответ — orthonormal basis Col(A) состоит из q1,q2,q3, и

**$Q=\frac12\begin{pmatrix}1&1&-1\\1&-1&1\\1&1&1\\1&-1&-1\end{pmatrix}$**, **$R=\begin{pmatrix}2&1&1\\0&1&-2\\0&0&1\end{pmatrix}$**.

Проверка columns — $a_1=2q_1$, $a_2=q_1+q_2$, $a_3=q_1-2q_2+q_3$. Проверка orthonormality — $Q^TQ=I_3$.

## Q5 · Spectrum from row sums and the kernel · 14 points
A symmetric 3×3, каждая row sum равна 3. Поэтому $A\mathbf1=3\mathbf1$, то есть 3 eigenvalue.

Даны два LI vectors в Null(A), следовательно GM eigenvalue 0 не меньше 2. Вместе с nonzero eigenvalue 3 это даёт весь spectrum **3,0,0**.

Можно выбрать orthonormal basis $q_1=(1,1,1)^T/\sqrt3$, $q_2=(1,-1,0)^T/\sqrt2$, $q_3=(1,1,-2)^T/\sqrt6$. Последние два vectors имеют сумму coordinates 0 и лежат в span заданных kernel vectors.

Явно через vectors из условия $q_2=(x_2-x_1)/\sqrt2$, $q_3=-(x_1+x_2)/\sqrt6$. Значит оба действительно принадлежат Null(A), а их dot product равен 0.

Возьми **$Q=\begin{pmatrix}1/\sqrt3&1/\sqrt2&1/\sqrt6\\1/\sqrt3&-1/\sqrt2&1/\sqrt6\\1/\sqrt3&0&-2/\sqrt6\end{pmatrix}$**, **$\Lambda=\operatorname{diag}(3,0,0)$**. Тогда $Q^TAQ=\Lambda$.

Spectral decomposition даёт $A=3q_1q_1^T=J$. Поэтому **$A^4=81q_1q_1^T=27J=\begin{pmatrix}27&27&27\\27&27&27\\27&27&27\end{pmatrix}$**.

Проверка structural результата — J действительно имеет row sums 3 и отправляет оба заданных kernel vectors в zero. Не нужно восстанавливать девять entries по отдельности.

## Q6 · Associated matrix and positive definiteness · 10 points
Форма $2x_1^2+2x_2^2+2x_3^2-2x_1x_2-2x_2x_3$ имеет symmetric matrix

**$A=\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}$**.

Mixed coefficient −2 делится пополам между symmetric entries, поэтому a12=a21=−1, аналогично a23=a32=−1.

Leading principal minors $\Delta_1=2$, $\Delta_2=4-1=3$, $\Delta_3=2(4-1)-2=4$. Все positive, поэтому **A positive definite by Sylvester's Criterion**.

Альтернативный direct proof — $q(x)=x_1^2+(x_1-x_2)^2+(x_2-x_3)^2+x_3^2$. Sum squares обращается в 0 только при x=0, поэтому strictly positive для nonzero x.

## Q7 · A³ = A constrains the eigenvalues · 6 points
Возьми eigenpair $Av=\lambda v$ с v≠0. Тогда $A^3v=\lambda^3v$, но по условию $A^3v=Av=\lambda v$.

Значит $(\lambda^3-\lambda)v=0$, и из v≠0 следует $\lambda^3-\lambda=\lambda(\lambda-1)(\lambda+1)=0$.

Ответ **$\lambda\in\{0,1,-1\}$**. Здесь не требуется diagonalizability и не нужно утверждать, что все три значения обязательно встречаются.

## Q8 · A sum of eigenvectors · 6 points
Eigenvalues λ1≠λ2, значит corresponding eigenvectors x1,x2 LI. В частности, x1+x2≠0.

Предположи $A(x_1+x_2)=\mu(x_1+x_2)$. По linearity и eigenvector equations получаем $(\lambda_1-\mu)x_1+(\lambda_2-\mu)x_2=0$.

LI forces λ1−μ=0 и λ2−μ=0, откуда λ1=λ2, contradiction. Поэтому **x1+x2 не eigenvector A**.

Обязательный шаг — обосновать LI. Нельзя просто сказать, что разные directions «не складываются в eigenvector».

## Q9(a) · Cayley–Hamilton for a diagonalizable matrix · 6 points
По условию $A=X\Lambda X^{-1}$. Для любого polynomial p имеем $p(A)=Xp(\Lambda)X^{-1}$, поскольку это верно для каждой power и constant term.

Все diagonal entries Λ являются roots $p_A(t)=\det(A-tI)$. Поэтому $p_A(\Lambda)=0$.

Отсюда **$p_A(A)=(-1)^nA^n+a_{n-1}A^{n-1}+\cdots+a_1A+a_0I=0$**.

Это proof требуемой Cayley–Hamilton identity с использованием diagonalizability, данной в задаче. Просто сослаться на theorem без доказательства здесь менее содержательно.

## Q9(b) · Express the inverse as a polynomial · 2 points
$\det A\ne0$ означает $a_0\ne0$. Умножь identity из part (a) на $A^{-1}$.

$(-1)^nA^{n-1}+a_{n-1}A^{n-2}+\cdots+a_2A+a_1I+a_0A^{-1}=0$.

Поэтому **$A^{-1}=-\frac1{a_0}\left[(-1)^nA^{n-1}+\sum_{k=1}^{n-1}a_kA^{k-1}\right]$**.

Не теряй coefficient $(-1)^n$ — он соответствует convention $\det(A-tI)$ из условия.

## Q10 · Positive definite square root · 6 points
По real Spectral Theorem $A=Q\Lambda Q^T$, где Q orthogonal, $\Lambda=\operatorname{diag}(\lambda_i)$ и λ_i>0, поскольку A PD.

Определи **$B=Q\operatorname{diag}(\sqrt{\lambda_i})Q^T$**. Тогда $B^2=Q\operatorname{diag}(\lambda_i)Q^T=A$.

B symmetric. Для x≠0 положи y=Q^Tx≠0. Получаем $x^TBx=\sum_i\sqrt{\lambda_i}y_i^2>0$. Поэтому B PD.

Нужно доказать обе части — B²=A и positive definiteness B. Покомпонентное извлечение square root из entries A не работает.

## Q11 · Shift a symmetric matrix to become PD · 4 points
По Spectral Theorem $A=Q\operatorname{diag}(\lambda_i)Q^T$. Обозначь $\lambda_{\min}=\min_i\lambda_i$ и выбери **$t_0=-\lambda_{\min}$**.

При t>t0 каждое $t+\lambda_i>0$. Поэтому $tI+A=Q\operatorname{diag}(t+\lambda_i)Q^T$ имеет только positive eigenvalues и PD.

Утверждение верно для любого real symmetric A, включая indefinite и singular. Не нужно предполагать заранее, что A PD.

# 17 · Last Review · Ten Checks Before Submitting
- **Dimensions:** правильно ли выбран shape результата и matrix representation?
- **Assumptions:** justified ли inverse, strict positivity и choice scalar field?
- **Parameters:** рассмотрены ли значения, при которых исчезает pivot или determinant?
- **Basis:** доказаны ли independence и spanning, либо применён dimension shortcut?
- **Coordinates:** column representation — coordinates image в требуемом basis?
- **Projection:** residual orthogonal target subspace? Для least squares $A^Tr=0$?
- **QR:** $Q^TQ=I$ и QR=A? Matching signs columns Q и rows R?
- **Spectrum:** roots суммируются в trace и перемножаются в determinant? AM и GM не перепутаны?
- **Quadratic form:** mixed coefficients поделены на 2? Для semidefinite проверены правильные minors?
- **Proof:** присутствуют nonzero vector, ключевое равенство и требуемый conclusion?

## Что повторить по этому sample
В данном sample least squares/projection, Gram–Schmidt/QR, symmetric diagonalization, quadratic forms, PD square root и spectral shift суммарно занимают 62 points. Это приоритет для тренировки именно этого варианта, а не прогноз структуры следующего final.

После чтения реши Q2, Q3(a), Q4 и Q5 на чистом листе. Затем воспроизведи Q7–Q11 без подсматривания. Если застрял, вернись к соответствующему proof template, а не только к конечному ответу.

## Source basis
Все темы собраны по 14 подробным конспектам MAT2040, связанным с 24 lecture chapters, assignments и tutorial materials. Разбор sample выполнен отдельно по MAT2040_final_sample.pdf, 20 December 2023.

Notation adj(A) в sample означает classical adjugate — transpose cofactor matrix. В complex sections Hermitian adjoint обозначен A*. Пределы применимости formulas указаны рядом с ними.
