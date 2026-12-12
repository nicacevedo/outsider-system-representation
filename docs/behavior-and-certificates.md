# Constructive theory IV: minimal behavioral quotients and uncertain-matrix certificates

[Canonical theory](canonical-theory.md) · [Coupled-system theory](coupled-system-theory.md) · [Research audit](research-audit.md) · [Independent verification](verify-audit.py)

**Status (2026-12-12):** conditional derivations extending the previous affine/polyhedral setting. The proofs below use standard parametric LP, convexity, error bounds and global-optimization machinery. They are not assertions of publication-level novelty or real-system validity.

## 1. Minimum exact linear *behavioral* quotient

The earlier Proposition 5 preserves literal coefficient maps. This can unnecessarily preserve redundant constraints. Here we characterize the minimum rank needed for physical feasibility behavior in a restricted but meaningful class.

Let $\Theta\subset\mathbb R^p$ be a full-dimensional compact convex polytope and $c\in C$ range over finitely many declared conditions/interventions. For every $\theta,c$, suppose

$$
X_\theta(c)=\{a\in\mathbb R^n:A(c)a\le h(c)+B(c)\theta\}
$$

is nonempty and uniformly bounded. The constraint normals are fixed within each condition. Include any known bounding inequalities in $A$. Define the canonical tight RHS vector

$$
s_i(\theta,c)=\max_{a\in X_\theta(c)} A_i(c)a.
$$

Then $X_\theta(c)=\{a:A(c)a\le s(\theta,c)\}$: every truly feasible action satisfies the tighter inequalities, and $s\le h+B\theta$ componentwise gives the reverse inclusion. Thus equality of the tight RHS vectors is **equivalent** to equality of feasible regions, unlike equality of literal RHS coefficients.

By LP duality,

$$
s_i(\theta,c)=\min_{\lambda\ge0:\ A(c)^\top\lambda=A_i(c)^\top}
\lambda^\top[h(c)+B(c)\theta].
$$

The feasible dual polyhedron is pointed and independent of $\theta$; it has finitely many vertices and each finite optimum is attained at one. Therefore each $s_i$ is continuous piecewise affine (concave) on $\Theta$.

Define $V_{\rm feas}$ as the span of gradients of every $s_i(\cdot,c)$ on all full-dimensional affine regions inside $\Theta$. Let $T$ be any linear encoding.

### Proposition 9 (exact minimum-rank feasible-behavior quotient)

The encoding $r=T\theta$ preserves the entire family of feasible regions, i.e. $T\theta=T\theta'$ implies $X_\theta(c)=X_{\theta'}(c)$ for all $c$, **iff**

$$
V_{\rm feas}\subseteq \operatorname{rowspan}(T).
$$

The minimum rank is $\dim V_{\rm feas}$.

**Proof.** Necessity: take an interior point of any full-dimensional affine region. For every $v\in\ker T$, a sufficiently small displacement along $v$ stays in the region and in $\Theta$. If the feasible sets agree, the canonical support values agree; hence each active gradient is orthogonal to $v$. Thus all gradients lie in $(\ker T)^\perp$. Sufficiency: for two interior points in the same fiber, approximate their segment if needed by parallel segments avoiding region boundaries except at finitely many breakpoints (or use the continuous piecewise-affine directional restrictions). Along each affine piece the derivative in direction $\theta'-\theta\in\ker T$ is zero. Continuity yields equal support values along the segment. More explicitly, for boundary endpoints contract both toward the same interior point by the same factor, so their difference remains in $\ker T$; the interior result extends by continuity. Hence the feasible sets agree at every condition. Choose rows spanning $V_{\rm feas}$ for minimum rank. QED.

This is a rank result for *linear* encodings of mechanism parameters, not a minimum bit complexity or runtime theorem. Computing all full-dimensional affine pieces or projecting their uncertainty sets can be expensive. For lower-dimensional priors work in affine-hull coordinates. For changing constraint normals, a canonical finite support-direction list is not generally available.

### Physical outcome and future observation extensions

Suppose $Y_\theta(a;c)=Y_0(a;c)+G(a,c)\theta$ is affine in $a$ for each $\theta$ and affine in $\theta$ for each $a$. Let $V_Y$ span the rows of $G(a,c)$ over the declared action domain. If for every $c$ the common feasible set has nonempty interior in $\mathbb R^n$, preservation of action-indexed outcomes on feasible actions requires preservation of the entire affine map: equality on a common open set implies equality everywhere. The same nullspace argument as Proposition 5 then gives the minimum linear rank for full feasible action–outcome behavior as $\dim(V_{\rm feas}+V_Y)$, with $V_Y$ computed using an affine spanning action set. Without common full-dimensionality, preserving the literal outcome maps is sufficient but may not be necessary; exact minimality is a fiber-level condition on the actual feasible domain.

Include affine observation-map rows $V_O$ if future learning is part of the contract and the required observation maps must be preserved exactly, with noise semantics retained. The minimum rank for these joint requirements is $\dim(V_{\rm feas}+V_Y+V_O)$ under the same assumptions. Store the *joint* projected set $T\Theta(I)$, not unrelated marginal ranges. If a future observation filter factors through $T$, projection commutes with filtering. This does not imply sufficiency for omitted observation or intervention mechanisms.

### Examples

1. $X_\theta=[0,\min(\theta_1,\theta_2)]$, $\theta_1\in[0.5,1.5]$, $\theta_2\in[2,3]$. The literal RHS has two independent parameter directions, but the canonical upper endpoint is always $\theta_1$. Feasible behavior requires only one linear coordinate.
2. The same constraints with both parameters in $[1,2]$ require both directions globally: each constraint is active on an open region. Local rank one does not imply global rank one.
3. An intervention removing the first constraint in example 1 makes $\theta_2$ consequential. The baseline quotient is no longer sufficient for the expanded intervention contract.

This is a precise distinction between coefficient, behavior and query sufficiency, with a constructive characterization for one previously unresolved case. It does not settle general nonlinear behavioral reduction or preserve unknown causal mechanisms outside the modeled family.

## 2. Uniform repair of uncertain physical constraint violations

Let $K$ be a compact convex hard action domain of diameter $D$ in a declared norm. For every $\theta\in\Theta$, define

$$
X_\theta=\{b\in K:g_{\theta,i}(b)\le0,\ i=1,\ldots,m\},
$$

where the inequalities are convex in $b$. Suppose there exists a mechanism-specific anchor $x_\theta\in K$ with $g_{\theta,i}(x_\theta)\le-\sigma$ for all $i$ and a common positive margin $\sigma$.

### Lemma 1 (explicit uniform Slater repair)

For $b\in K$ with $\max_i[g_{\theta,i}(b)]_+\le\tau$, define $\lambda=\tau/(\sigma+\tau)$ and $b'=(1-\lambda)b+\lambda x_\theta$. Then

$$
b'\in X_\theta,\qquad
\|b-b'\|\le D\frac{\tau}{\sigma+\tau}.
$$

**Proof:** convexity gives $g_{\theta,i}(b')\le(1-\lambda)\tau-\lambda\sigma=0$. The distance is at most $\lambda D$. QED.

This elementary explicit error bound avoids assuming an unexplained uniform Hoffman constant. The margin must be justified independently, e.g. for a fixed common anchor by maximizing each affine-in-parameter constraint residual over the maintained polytope. Mechanism-specific anchors are allowed for *oracle comparator repair*, not for real implementation. For equality constraints incorporate known equalities in $K$; uncertain equalities cannot satisfy simultaneous strict inequalities and need another repair/regularity argument.

No uniform same-mechanism repair bound is automatic: $K=[0,1]$, $g_\theta(b)=\theta b\le0$, $\theta\in[0,1]$. For $\theta>0$, $X_\theta=\{0\}$; for $\theta=0$, $X_\theta=K$. The violation of $b=1$ tends to zero as $\theta\downarrow0$ but its distance from $X_\theta$ remains one. This is a genuine boundary of quantitative repair, not a numerical error.

## 3. Proposition 10: regret certificates for uncertain constraint matrices

Fix an objective weight and suppress its index. Suppose $K$ is a compact polytope, $\Theta$ a compact polytope, all $X_\theta$ nonempty, and

$$
A(\theta)b\le h(\theta),\qquad g(\theta)=g_0+G\theta,
$$

with $A,h$ affine in $\theta$. Let $a$ be common feasible, established exactly by vertex checking (constraint residuals for fixed $a$ are affine in $\theta$). Regret is

$$
R(a)=\max_{\theta\in\Theta,b\in X_\theta}g(\theta)^\top(a-b).
$$

Write $A(\theta)=A_0+\sum_i\theta_i A_i$. Partition the parameter bounding box into boxes with widths $d_i$ and use bounds on each coordinate $b_j$ of width $e_j$ from $K$. Relax products $\theta_i b_j$ with the four McCormick inequalities, in both the objective and the comparator constraints. Keep $K$ and $\Theta$ exact. Each product error is at most $d_i e_j/4$. For a relaxed point $(\theta,b,z)$ this gives

$$
\xi=\tfrac14\sum_{ij}|G_{ji}|d_i e_j,\qquad
\tau=\tfrac14\max_r\sum_{ij}|(A_i)_{rj}|d_i e_j.
$$

The first bounds objective-product error; the second bounds physical constraint violation in the original system. Assume the uniform Slater margin of Lemma 1, and $M=\sup_{\theta\in\Theta}\|g(\theta)\|_*$. Repair the projected comparator (which may be infeasible) in the same mechanism. The LP relaxation maximum $\bar R_D$ on each nonempty box satisfies

$$
R_D(a)\le\bar R_D(a)
\le R_D(a)+\xi+MD\frac{\tau}{\sigma+\tau},
$$

where $D$ in the last term denotes the diameter of $K$, not the box label. Indeed every exact pair has an exact feasible lift, giving the lower inequality. At a relaxed maximizer, the objective differs from its actual cost difference by at most $\xi$; moving $b$ to its repaired feasible comparator changes that cost by at most $M\|b-b'\|$. Taking maxima proves the bound. Empty relaxed pieces can be discarded only with justified infeasibility; an exact nonempty piece is always relaxed-feasible.

Taking maxima over boxes yields a uniform additive upper gap $\eta$ independent of $a$. It vanishes with mesh size under the stated assumptions. For finite objective cells use weight vertices (regret is convex in the weight for fixed $a$) and the maximum over their gaps; finite mechanism alternatives are treated separately. The relaxed robust optimum $\bar r$ over the common feasible set satisfies $r_*\le\bar r\le r_*+\eta$. An exact relaxed optimizer has true regret at most $\bar r$; verified solver bounds must be added in practice. The outer optimization remains an LP over the fixed common feasible polytope, because every relaxed comparator vertex defines an affine function of $a$. Integer actions, nonconvex feasible sets and uncertain equalities are not covered by the repair proof.

### Qualitative convergence without uniform Slater

For the affine finite-dimensional case above, compactness still implies qualitative convergence of the LP upper envelopes even if the uniform repair bound fails. Suppose a sequence of partitions has mesh tending to zero; each relaxed point lies in the fixed compact $(\theta,b)$ domain, and product errors vanish uniformly. For any sequence of common feasible $a_n$, choose relaxed maximizing triples. A subsequence has convergent $a_n,\theta_n,b_n$, with product variables converging to exact products. The original constraints hold at the limit by continuity. The limiting relaxed objective is therefore bounded by the exact regret at the limiting action. The exact regret is Lipschitz in $a$ with constant $M$ (supremum over a fixed comparator graph). This gives a contradiction to any positive uniform relaxation gap along the sequence. Hence $\sup_a(\bar R_n(a)-R(a))\to0$ on the compact common feasible set.

This argument supplies no computable rate and may converge too slowly for useful certification. It relies on compactness and a closed exact joint graph; it does not imply same-mechanism repair or continuity of every system's optimal response. The earlier document's caution about missing uniform repair constants concerns quantitative certificates, not impossibility of all convergence.

## 4. New continuous numerical example

Let $\theta\in[0,1]$, $K=[0,1]$, $X_\theta=\{b:(1+\theta)b\le1\}$, objective $-\theta b$. The common feasible interval is $[0,1/2]$ and its minimax action is $a=1/2$ (regret is nonincreasing in $a$). The exact worst regret is

$$
\max_{0\le\theta\le1}\theta[(1+\theta)^{-1}-1/2]
=(3-2\sqrt2)/2\approx0.085786438.
$$

It occurs at $\theta=\sqrt2-1$. Vertex-only parameter evaluation falsely returns zero. Anchor $0$ gives $\sigma=1$, $D=M=1$. Partition $\theta$ into $n$ equal boxes and use the global comparator bound $[0,1]$. Then $\xi=\tau=1/(4n)$ and the certified theoretical relaxation gap is $\xi+\tau/(1+\tau)$.

The independent SciPy LP checks gave:

| Boxes | Computed relaxed maximum | Theoretical maximum excess |
|---:|---:|---:|
| 1 | 0.250000000 | 0.450000000 |
| 2 | 0.166666667 | 0.236111111 |
| 4 | 0.125000000 | 0.121323529 |
| 8 | 0.104166667 | 0.061553030 |
| 16 | 0.095108696 | 0.031009615 |
| 32 | 0.090353261 | 0.015564438 |

Every numerical result agrees with the theoretical inequality and refinement decreases the computed upper envelope. The LP output is a floating-point check, not a formally verified solver certificate; the theoretical bound follows from the proof. The example is synthetic and small. The numerical relaxation can be conservative; tighter bounds, branch-and-bound, dual verification and adaptive partition selection are next steps.

## 5. Structural discrepancy beyond the library: a conditional bridge

An independent uncertainty model can omit reality. A bounded discrepancy claim needs a specific target and domain. If for each possible real system $S$ outside a reference class there exists one reference $\widetilde S$ such that the loss for **the same executable answer** satisfies $\ell_q(a,S)\le\ell_q(a,\widetilde S)+\delta_q$ uniformly over the candidate procedures, then the reference robust certificate plus $\delta_q$ transfers. This is a conditional inequality, not a way to estimate $\delta_q$ from a good nominal fit.

For strict feasibility, do not use an additive regret allowance to excuse infeasibility. For example, if every relevant physical constraint of reality differs from the reference by at most a justified $\delta_g$, enforce the reference margin $g_{\widetilde S}(a)\le-\delta_g$. For oracle cost comparison also require a bound on truly feasible comparators (outer set or justified repair and outcome error). For paired interventions use the same structural correspondence across conditions; independent pointwise discrepancy bounds imply a sum bound for finite differences, not necessarily an accurate derivative. The impossibility examples in the repository show why such bridge assumptions cannot be inferred from baseline agreement.

## 6. Links to established research

- Hoffman (1952), *On Approximate Solutions of Systems of Linear Inequalities*, [NIST record](https://doi.org/10.6028/jres.049.024): classical feasibility error bounds.
- McCormick (1976), convex underestimators for factorable nonconvex programs: prior foundation for the relaxation; see [coupled-system theory](coupled-system-theory.md).
- Gál & Nedoma (1972), [Multiparametric Linear Programming](https://doi.org/10.1287/mnsc.18.7.406): parametric LP regions and solution structure.
- [On Polyhedral Projection and Parametric Programming](https://doi.org/10.1007/s10957-008-9384-4) (2008): connects projections and parametric LP.
- [Equivalence between polyhedral projection, multiple objective linear programming and vector linear programming](https://doi.org/10.1007/s00186-016-0554-0) (2016): computational relationship with multiple-objective geometry.
- Rockafellar & Wets (1998), *Variational Analysis*; Bonnans & Shapiro (2000), *Perturbation Analysis of Optimization Problems*: behavior and solution stability.

These restricted characterizations and bounds are useful next steps in the project. Their novelty must be assessed against parametric-programming, set-membership and robust-regret literature. The broader challenge is a jointly evidence-supported representation with uncertain nonlinear constraints, compositional interfaces, sequential information and economic/causal response requirements; none is solved in full by these lemmas.

## Implementation extension (December 12)

[Constructive theory V](joint-evidence-and-certification.md) implements exact small-instance dual-support and active-region enumeration for Proposition 9, verifies LP upper bounds using nonnegative rational dual proposals and exact box residuals, and combines these upper certificates with exact witnessed outer master bounds. This does not yet provide general-purpose multiparametric or robust optimization software. The new examples cover shared measurement bias, redundant/switching constraints and competing continuous mechanisms.
