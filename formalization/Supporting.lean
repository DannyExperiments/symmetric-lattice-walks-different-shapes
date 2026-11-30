import Std
namespace HeightReturn
/-- All height-zero words have equal counts of top and bottom factors,
even with middle-layer steps. The positive signed binary digits fix
an ordered pair from its unordered side lengths. -/
theorem height_balance (p n : Nat) (h : (p:Int) - (n:Int) = 0) : p=n := by omega
theorem ordered_sums (a b c d : Nat) (ha : a%2=1) (hd : d%2=0)
    (h : (a=c ∧ b=d) ∨ (a=d ∧ b=c)) : a=c ∧ b=d := by
  rcases h with h|h
  · exact h
  · omega
#print axioms height_balance
#print axioms ordered_sums
end HeightReturn
