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

