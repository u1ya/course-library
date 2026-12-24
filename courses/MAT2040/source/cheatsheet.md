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

