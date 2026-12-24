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

