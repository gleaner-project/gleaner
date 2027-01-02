/-
Copyright 2026 Anthropic, PBC, for the four theorems in the namespace `GleanerTaken`.
They are taken from `lsernau/grh-lean`, commit 72fead1, files `Lib/General/Analysis/GaussianIntegral.lean` and
`Lib/General/LinearAlgebra/MinorProducts.lean`. Changes: the namespace, and only what Hadamard's inequality needs.
Licensed under the Apache License, Version 2.0. You may obtain a copy at http://www.apache.org/licenses/LICENSE-2.0
The last theorem, for real matrices, is by the Gleaner authors, under the same licence.
-/
import Mathlib

/-!
# Hadamard's inequality for positive semidefinite matrices

The determinant of a positive semidefinite matrix is at most the product of its diagonal entries.

* `Gleaner.det_le_prod_diag_of_posSemidef`: real matrices
* `GleanerTaken.hadamard_det_inequality`: complex matrices
-/

namespace GleanerTaken
open Matrix Norms.L2Operator ComplexOrder Fintype Finset Fin
variable {n : Type _} [Fintype n] [DecidableEq n]

/-- If `H` is positive definite and `Θ + Θᴴ - H` is positive semidefinite, then every eigenvalue
`l` of `H⁻¹ (Θ + Θ)` has real part at least `1`. -/
lemma one_le_re_of_mem_roots_charpoly_inv_mul {Θ H : Matrix n n ℂ} (hH : H.PosDef)
    (h_sub : (Θ + Θᴴ - H).PosSemidef) {l : ℂ} (hl : l ∈ (H⁻¹ * (Θ + Θ)).charpoly.roots) :
    1 ≤ l.re := by
  -- For an eigenvector `v`, `l.re * vᴴ H v = vᴴ (Θ + Θᴴ) v ≥ vᴴ H v > 0`.
  obtain ⟨v, hv_ne, hv⟩ : ∃ v : n → ℂ, v ≠ 0 ∧ l • v = (H⁻¹ * (Θ + Θ)) *ᵥ v := by
    simpa [eval_charpoly, ← exists_mulVec_eq_zero_iff, sub_mulVec, sub_eq_zero] using
      Polynomial.isRoot_of_mem_roots hl
  have h_eigen : l • H *ᵥ v = Θ *ᵥ v + Θ *ᵥ v := by
    simp [← mulVec_smul, hv, ← add_mulVec, hH.det_pos.ne']
  obtain ⟨h_pos, h_im⟩ : 0 < (star v ⬝ᵥ H *ᵥ v).re ∧ 0 = (star v ⬝ᵥ H *ᵥ v).im :=
    Complex.pos_iff.1 (hH.dotProduct_mulVec_pos hv_ne)
  have h_re : l.re * (star v ⬝ᵥ H *ᵥ v).re = 2 * (star v ⬝ᵥ Θ *ᵥ v).re := by
    simpa [← h_im, two_mul] using congrArg (fun w : n → ℂ ↦ (star v ⬝ᵥ w).re) h_eigen
  have h_le : (star v ⬝ᵥ H *ᵥ v).re ≤ 2 * (star v ⬝ᵥ Θ *ᵥ v).re := by
    simpa [add_mulVec, sub_mulVec, mulVec_conjTranspose, dotProduct_star, ← dotProduct_mulVec,
      two_mul] using h_sub.re_dotProduct_nonneg v
  exact le_of_mul_le_mul_right (by rwa [one_mul, h_re]) h_pos

/-- Ostrowski–Taussky inequality: if `H` and `Θ + Θᴴ - H` are positive semidefinite complex matrices
indexed by `n`, then `|det H| ≤ 2 ^ card n |det Θ|`. -/
lemma ostrowski_taussky {Θ H : Matrix n n ℂ} (hH : H.PosSemidef)
    (h_sub : (Θ + Θᴴ - H).PosSemidef) : ‖H.det‖ ≤ 2 ^ card n * ‖Θ.det‖ := by
  by_cases h_det : H.det = 0
  · simp [h_det]
  set M : Matrix n n ℂ := H⁻¹ * (Θ + Θ)
  have h_root (l : ℂ) (hl : l ∈ M.charpoly.roots) : 1 ≤ ‖l‖ :=
    (one_le_re_of_mem_roots_charpoly_inv_mul (hH.posDef_iff_det_ne_zero.2 h_det) h_sub hl).trans
      l.re_le_norm
  -- The determinant of `M` is the product of its eigenvalues.
  have h_prod : 1 ≤ ‖M.det‖ := by
    rw [det_eq_prod_roots_charpoly]
    exact Multiset.prod_induction (1 ≤ ‖·‖) _
      (fun a b ha hb ↦ by simpa using one_le_mul_of_one_le_of_one_le ha hb) norm_one.ge h_root
  have h_norm : ‖M.det‖ = 2 ^ card n * ‖Θ.det‖ / ‖H.det‖ := by simp [M, ← two_smul ℂ, field]
  rwa [h_norm, one_le_div (norm_pos_iff.2 h_det)] at h_prod

/-- Fischer's inequality: for a positive semidefinite complex matrix z in 2×2 block form,
|det z| ≤ |det z₁₁| · |det z₂₂|, with z₁₁, z₂₂ the diagonal blocks. -/
theorem fischer_det_inequality {m : Type*} [Fintype m] [DecidableEq m]
    {z : Matrix (m ⊕ n) (m ⊕ n) ℂ} (hz : z.PosSemidef) :
    ‖z.det‖ ≤ ‖z.toBlocks₁₁.det‖ * ‖z.toBlocks₂₂.det‖ := by
  -- Write `z = (A B; Bᴴ D)` and put `Θ = (A 2B; 0 D)`, so that `Θ + Θᴴ = z + z`. The
  -- Ostrowski–Taussky inequality bounds `‖det (z + z)‖` by `2 ^ card * ‖det A‖ * ‖det D‖`, and
  -- the factor `2 ^ card` cancels against `det (z + z) = 2 ^ card * det z`.
  let Θ := fromBlocks z.toBlocks₁₁ (z.toBlocks₁₂ + z.toBlocks₁₂) 0 z.toBlocks₂₂
  have hΘ_add : Θ + Θᴴ = z + z := by
    ext (i | i) (j | j) <;> simp [Θ, hz.1.apply, toBlocks₁₁, toBlocks₁₂, toBlocks₂₂]
  have h_bound : ‖(z + z).det‖ ≤ 2 ^ Fintype.card (m ⊕ n) * ‖Θ.det‖ :=
    ostrowski_taussky (hz.add hz) (by simp [hΘ_add, PosSemidef.zero])
  simpa [← two_smul ℂ z, Θ] using h_bound

/-- Hadamard's inequality: for a positive semidefinite complex matrix z, |det z| is at most the
product of the |z_ii|.

A weaker form of Hadamard's inequality as in Horn and Johnson, omitting the equality case. -/
theorem hadamard_det_inequality {k : ℕ} {z : Matrix (Fin k) (Fin k) ℂ} (hz : z.PosSemidef) :
    ‖z.det‖ ≤ ∏ i : Fin k, ‖z i i‖ := by
  induction k with
  | zero => simp [prod_univ_zero]
  | succ k ih =>
    -- split off the last row and column by Fischer's inequality
    let z' : Matrix (Fin k ⊕ Fin 1) (Fin k ⊕ Fin 1) ℂ := z.submatrix finSumFinEquiv finSumFinEquiv
    have h_last : z'.toBlocks₂₂.det = z (last k) (last k) := det_unique _
    calc ‖z.det‖ = ‖z'.det‖ := by rw [det_submatrix_equiv_self]
      _ ≤ ‖z'.toBlocks₁₁.det‖ * ‖z'.toBlocks₂₂.det‖ := fischer_det_inequality (hz.submatrix _)
      _ ≤ (∏ i : Fin k, ‖z i.castSucc i.castSucc‖) * ‖z (last k) (last k)‖ := by
        rw [h_last]
        gcongr
        exact ih (hz.submatrix castSucc)
      _ = ∏ i : Fin (k + 1), ‖z i i‖ := (prod_univ_castSucc fun i ↦ ‖z i i‖).symm

end GleanerTaken

namespace Gleaner

open scoped MatrixOrder ComplexOrder in
/-- Hadamard's inequality: the determinant of a real positive semidefinite matrix is at most the product of its diagonal
entries. -/
theorem det_le_prod_diag_of_posSemidef {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ)
    (hA : A.PosSemidef) : A.det ≤ ∏ i, A i i := by
  have hz : (A.map (fun x : ℝ => (x : ℂ))).PosSemidef := by
    obtain ⟨B, hB⟩ := CStarAlgebra.nonneg_iff_eq_star_mul_self.mp hA.nonneg
    rw [Matrix.star_eq_conjTranspose] at hB
    have h : A.map (fun x : ℝ => (x : ℂ)) = (B.map (fun x : ℝ => (x : ℂ))).conjTranspose * B.map (fun x : ℝ => (x : ℂ)) := by
      rw [hB]; ext i j; simp [Matrix.mul_apply, Matrix.map_apply, Matrix.conjTranspose_apply]
    rw [h]; exact Matrix.posSemidef_conjTranspose_mul_self _
  have h := GleanerTaken.hadamard_det_inequality hz
  have hdet : (A.map (fun x : ℝ => (x : ℂ))).det = ((A.det : ℝ) : ℂ) := (Complex.ofRealHom.map_det A).symm
  rw [hdet, Complex.norm_real, Real.norm_of_nonneg hA.det_nonneg] at h
  refine h.trans_eq (Finset.prod_congr rfl fun i _ => ?_)
  rw [Matrix.map_apply, Complex.norm_real, Real.norm_of_nonneg hA.diag_nonneg]

end Gleaner
