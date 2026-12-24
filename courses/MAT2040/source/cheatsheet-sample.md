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

