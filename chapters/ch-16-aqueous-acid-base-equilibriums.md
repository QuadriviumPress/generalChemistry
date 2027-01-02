---
downloads:
  - file: ../exports/ch-16-aqueous-acid-base-equilibriums.pdf
    title: Download chapter PDF
    static: true
---

(src-averill-1-0-ch16)=

# Chapter 16 Aqueous Acid--Base Equilibriums

[Application Problems](#review-16-practice) · [Comparing acidities](#worked-16) · [Before you move on](#check-16)

```{admonition} How does a tenfold increase in hydrogen ion activity affect pH?
:class: dropdown qp-review qp-chapter

The pH decreases by one because it is the negative base-ten logarithm of that activity.
```

Many vital chemical and physical processes take place exclusively in aqueous solution, including the complex biochemical reactions that occur in living organisms and the reactions that rust and corrode steel objects, such as bridges, ships, and automobiles. Among the most important reactions in aqueous solution are those that can be categorized as acid--base, precipitation, and complexation reactions. So far, our discussions of these reactions have been largely qualitative. In this chapter and [Chapter 17 \"Solubility and Complexation Equilibriums\"](/chapters/ch-17-solubility-and-complexation-eq.md#src-averill-1-0-ch17), however, we take a more quantitative approach to understanding such reactions, using the concept of chemical equilibrium that we developed in [Chapter 15 \"Chemical Equilibrium\"](/chapters/ch-15-chemical-equilibrium.md#src-averill-1-0-ch15) for simple gas-phase reactions. We will begin by revisiting acid--base reactions in a qualitative fashion and then develop quantitative methods to describe acid--base equilibriums. In [Chapter 17 \"Solubility and Complexation Equilibriums\"](/chapters/ch-17-solubility-and-complexation-eq.md#src-averill-1-0-ch17), we will use the same approach to describe the equilibriums involved in the dissolution of sparingly soluble solids and the formation of metal complexes.

![Seven color bars across pH 1 to 10. Thymol blue changes red to yellow near pH 1.2 to 2.8 and yellow to blue near 8.0 to 9.6. Bromophenol blue goes yellow to blue, methyl red red to yellow, bromocresol purple yellow to purple, bromothymol blue yellow to blue, phenol red yellow to red, and phenolphthalein colorless to pink, each over its own range.](/images/replacements/fig-16-opener-indicators.svg)

**Indicators are used to monitor changes in pH.** The pH of a solution can be monitored using an acid--base indicator, a substance that undergoes a color change within a specific pH range that is characteristic of that indicator. The color changes for seven commonly used indicators over a pH range of 1--10 are shown here, using the transition ranges and approximate colors of Figure 16.23.

*Diagram credit:* original diagram for this edition ([CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/)).

In [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04), we described how acid rain can adversely affect the survival of marine life and plant growth. Many significant phenomena, such as acid rain, can be understood only in terms of the acid--base behavior of chemical species. As we expand our discussion of acid--base behavior in this chapter, you will learn why lemon slices are served with fish, why the strengths of acids and bases can vary over many orders of magnitude, and why rhubarb leaves are toxic to humans. You will also understand how the pH of your blood is kept constant, even though you produce large amounts of acid when you exercise.

(src-averill-1-0-ch16-s01)=

## 16.1 The Autoionization of Water

````````````{note} Learning Objectives

1.  To understand the autoionization reaction of liquid water.
2.  To know the relationship among pH, pOH, and p*K*<sub>w</sub>.

````````````

As you learned in [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04) and [Chapter 8 \"Ionic versus Covalent Bonding\"](/chapters/ch-08-ionic-versus-covalent-bonding.md#src-averill-1-0-ch08), acids and bases can be defined in several different ways ([Table 16.1 \"Definitions of Acids and Bases\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-t01)). Recall that the Arrhenius definition of an acid is a substance that dissociates in water to produce H<sup>+</sup> ions (protons), and an Arrhenius base is a substance that dissociates in water to produce OH<sup>−</sup> (hydroxide) ions. According to this view, an acid--base reaction involves the reaction of a proton with a hydroxide ion to form water. Although Brønsted and Lowry defined an acid similarly to Arrhenius by describing an acid as any substance that can *donate* a proton, the Brønsted--Lowry definition of a base is much more general than the Arrhenius definition. In Brønsted--Lowry terms, a base is any substance that can *accept* a proton, so a base is not limited to just a hydroxide ion. This means that for every Brønsted--Lowry acid, there exists a corresponding conjugate base with one fewer proton, as we demonstrated in [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04). Consequently, all Brønsted--Lowry acid--base reactions actually involve *two* conjugate acid--base pairs and the transfer of a *proton* from one substance (the acid) to another (the base). In contrast, the Lewis definition of acids and bases, discussed in [Chapter 8 \"Ionic versus Covalent Bonding\"](/chapters/ch-08-ionic-versus-covalent-bonding.md#src-averill-1-0-ch08), focuses on accepting or donating *pairs of electrons* rather than protons. A Lewis base is an electron-pair donor, and a Lewis acid is an electron-pair acceptor.

(src-averill-1-0-ch16-s01-t01)=

Table 16.1 Definitions of Acids and Bases

````````{list-table}
:header-rows: 1

- -  
  - Acids
  - Bases
- - Arrhenius
  - H<sup>+</sup> donor
  - OH<sup>−</sup> donor
- - Brønsted--Lowry
  - H<sup>+</sup> donor
  - H<sup>+</sup> acceptor
- - Lewis
  - electron-pair acceptor
  - electron-pair donor

````````

Because this chapter deals with acid--base equilibriums in *aqueous solution*, our discussion will use primarily the Brønsted--Lowry definitions and nomenclature. Remember, however, that all three definitions are just different ways of looking at the same kind of reaction: a proton is an acid, and the hydroxide ion is a base---no matter which definition you use. In practice, chemists tend to use whichever definition is most helpful to make a particular point or understand a given system. If, for example, we refer to a base as having one or more lone pairs of electrons that can accept a proton, we are simply combining the Lewis and Brønsted--Lowry definitions to emphasize the characteristic properties of a base.

In [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04), we also introduced the acid--base properties of water, its *autoionization reaction*, and the definition of pH. The purpose of this section is to review those concepts and describe them using the concepts of chemical equilibrium developed in [Chapter 15 \"Chemical Equilibrium\"](/chapters/ch-15-chemical-equilibrium.md#src-averill-1-0-ch15).

### Acid--Base Properties of Water

The structure of the water molecule, with its polar O--H bonds and two lone pairs of electrons on the oxygen atom, was described in [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04) and [Chapter 8 \"Ionic versus Covalent Bonding\"](/chapters/ch-08-ionic-versus-covalent-bonding.md#src-averill-1-0-ch08), and the structure of liquid water was discussed in [Chapter 13 \"Solutions\"](/chapters/ch-13-solutions.md#src-averill-1-0-ch13). Recall that because of its highly polar structure, liquid water can act as either an acid (by donating a proton to a base) or a base (by using a lone pair of electrons to accept a proton). For example, when a strong acid such as HCl dissolves in water, it dissociates into chloride ions (Cl<sup>−</sup>) and protons (H<sup>+</sup>). As you learned in [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04), the proton, in turn, reacts with a water molecule to form the *hydronium ion* (H<sub>3</sub>O<sup>+</sup>):

(src-averill-1-0-ch16-s01-s01-eq01)=

Equation 16.1

$$\left. \underset{\text{acid}}{\text{HCl(aq)~}} + \underset{\text{base}}{\text{H}_{2}\text{O(l)}}\rightarrow\underset{\text{acid}}{\text{H}_{3}\text{O}^{+}\text{(aq)~}} + \underset{\text{base}}{\text{Cl}^{-}\text{(aq)}} \right.$$

In this reaction, HCl is the acid, and water acts as a base by accepting an H<sup>+</sup> ion. The reaction in [Equation 16.1](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s01-eq01) is often written in a simpler form by removing H<sub>2</sub>O from each side:

(src-averill-1-0-ch16-s01-s01-eq02)=

Equation 16.2

HCl(aq) → H<sup>+</sup>(aq) + Cl<sup>−</sup>(aq)

In [Equation 16.2](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s01-eq02), the hydronium ion is represented by H<sup>+</sup>, although free H<sup>+</sup> ions do not exist in liquid water.

Water can also act as an acid, as shown in [Equation 16.3](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s01-eq03). In this equilibrium reaction, H<sub>2</sub>O donates a proton to NH<sub>3</sub>, which acts as a base:

(src-averill-1-0-ch16-s01-s01-eq03)=

Equation 16.3

$$\left. \underset{\text{acid}}{\text{H}_{2}\text{O(l)~}}\text{~+~}\underset{\text{base}}{\text{NH}_{3}\text{(aq)}}\rightleftharpoons\underset{\text{acid}}{\text{NH}_{4}{}^{+}(\text{aq)~}} + \underset{\text{base}}{\text{OH}^{-}\text{(aq)}} \right.$$

Thus water is amphiprotic[^chem-1], meaning that it can behave as either an acid or a base, depending on the nature of the other reactant. Notice that [Equation 16.3](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s01-eq03) is an equilibrium reaction as indicated by the double arrow.

### The Ion-Product Constant of Liquid Water

Because water is amphiprotic, one water molecule can react with another to form an OH<sup>−</sup> ion and an H<sub>3</sub>O<sup>+</sup> ion in an autoionization process:

(src-averill-1-0-ch16-s01-s02-eq01)=

Equation 16.4

$$\left. \text{2H}_{2}\text{O(l)}\rightleftharpoons\text{H}_{3}\text{O}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$$

The equilibrium constant *K* for this reaction can be written as follows:

(src-averill-1-0-ch16-s01-s02-eq02)=

Equation 16.5

$$K = \frac{\lbrack\text{H}_{3}\text{O}^{+}\rbrack\lbrack\text{OH}^{-}\rbrack}{{\lbrack\text{H}_{2}\text{O}\rbrack}^{2}}$$

When pure liquid water is in equilibrium with hydronium and hydroxide ions at 25°C, the concentrations of the hydronium ion and the hydroxide ion are equal: \[H<sub>3</sub>O<sup>+</sup>\] = \[OH<sup>−</sup>\] = 1.003 × 10<sup>−7</sup> M. Thus the number of dissociated water molecules is very small indeed, approximately 2 ppb. We can calculate \[H<sub>2</sub>O\] at 25°C from the density of water at this temperature (0.997 g/mL):

Equation 16.6

$$\lbrack\text{H}_{2}\text{O}\rbrack = \frac{\text{mol}}{\text{L}} = \left( \frac{0.997\text{~g}}{\text{mL}} \right)\left( \frac{1\text{~mol}}{18.02\text{~g}} \right)\left( \frac{1000\text{~mL}}{\text{L}} \right) = 55.3\text{~M}$$

With so few water molecules dissociated, the equilibrium of the autoionization reaction ([Equation 16.4](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s02-eq01)) lies far to the left. Consequently, \[H<sub>2</sub>O\] is essentially unchanged by the autoionization reaction and can be treated as a constant. Incorporating this constant into the equilibrium expression allows us to rearrange [Equation 16.5](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s02-eq02) to define a new equilibrium constant, the ion-product constant of liquid water (*K*<sub>w</sub>)[^chem-2]:

(src-averill-1-0-ch16-s01-s02-eq04)=

Equation 16.7

$$\begin{aligned}
{K{\lbrack\text{H}_{2}\text{O}\rbrack}^{2}} & {= \lbrack\text{H}_{3}\text{O}^{+}\rbrack\lbrack\text{OH}^{-}\rbrack} \\
K_{w} & {= \lbrack\text{H}_{3}\text{O}^{+}\rbrack\lbrack\text{OH}^{-}\rbrack}
\end{aligned}$$

Substituting the values for \[H<sub>3</sub>O<sup>+</sup>\] and \[OH<sup>−</sup>\] at 25°C into this expression,

Equation 16.8

$$K_{\text{w}} = (1.003 \times 10^{- 7})(1.003 \times 10^{- 7}) = 1.006 \times 10^{- 14}$$

Thus, to three significant figures, *K*<sub>w</sub> = 1.01 × 10<sup>−14</sup> M. Like any other equilibrium constant, *K*<sub>w</sub> varies with temperature, ranging from 1.15 × 10<sup>−15</sup> at 0°C to 4.99 × 10<sup>−13</sup> at 100°C.

In pure water, the concentrations of the hydronium ion and the hydroxide ion are equal, and the solution is therefore neutral. If \[H<sub>3</sub>O<sup>+</sup>\] \> \[OH<sup>−</sup>\], however, the solution is acidic, whereas if \[H<sub>3</sub>O<sup>+</sup>\] \< \[OH<sup>−</sup>\], the solution is basic. For an aqueous solution, the H<sub>3</sub>O<sup>+</sup> concentration is a quantitative measure of acidity: the higher the H<sub>3</sub>O<sup>+</sup> concentration, the more acidic the solution. Conversely, the higher the OH<sup>−</sup> concentration, the more basic the solution. In most situations that you will encounter, the H<sub>3</sub>O<sup>+</sup> and OH<sup>−</sup> concentrations from the dissociation of water are so small (1.003 × 10<sup>−7</sup> M) that they can be ignored in calculating the H<sub>3</sub>O<sup>+</sup> or OH<sup>−</sup> concentrations of solutions of acids and bases, but this is not always the case.

### The Relationship among pH, pOH, and p*K*<sub>w</sub>

The *pH scale* is a concise way of describing the H<sub>3</sub>O<sup>+</sup> concentration and hence the acidity or basicity of a solution. Recall from [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04) that pH and the H<sup>+</sup> (H<sub>3</sub>O<sup>+</sup>) concentration are related as follows:

(src-averill-1-0-ch16-s01-s03-eq01)=

Equation 16.9

$$\text{pH} = - \log_{10}\lbrack\text{H}^{+}\rbrack$$

(src-averill-1-0-ch16-s01-s03-eq02)=

Equation 16.10

$$\lbrack\text{H}^{+}\rbrack = 10^{- \text{pH}}$$

Because the scale is logarithmic, a pH difference of *1* between two solutions corresponds to a difference of a factor of *10* in their hydronium ion concentrations. (Refer to Essential Skills 3 in [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04), [Section 4.10 \"Essential Skills 3\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04-s10), if you need to refresh your memory about how to use logarithms.) Recall also that the pH of a neutral solution is 7.00 (\[H<sub>3</sub>O<sup>+</sup>\] = 1.0 × 10<sup>−7</sup> M), whereas acidic solutions have pH \< 7.00 (corresponding to \[H<sub>3</sub>O<sup>+</sup>\] \> 1.0 × 10<sup>−7</sup>) and basic solutions have pH \> 7.00 (corresponding to \[H<sub>3</sub>O<sup>+</sup>\] \< 1.0 × 10<sup>−7</sup>).

Similar notation systems are used to describe many other chemical quantities that contain a large negative exponent. For example, chemists use an analogous *pOH scale* to describe the hydroxide ion concentration of a solution. The pOH and \[OH<sup>−</sup>\] are related as follows:

(src-averill-1-0-ch16-s01-s03-eq03)=

Equation 16.11

$$\text{pOH} = - \log_{10}\lbrack\text{OH}^{-}\rbrack$$

(src-averill-1-0-ch16-s01-s03-eq04)=

Equation 16.12

$$\lbrack\text{OH}^{-}\rbrack = 10^{- \text{pOH}}$$

The constant *K*<sub>w</sub> can also be expressed using this notation, where p*K*<sub>w</sub> = −log *K*<sub>w</sub>.

Because a neutral solution has \[OH<sup>−</sup>\] = 1.0 × 10<sup>−7</sup>, the pOH of a neutral solution is 7.00. Consequently, the sum of the pH and the pOH for a neutral solution at 25°C is 7.00 + 7.00 = 14.00. We can show that the sum of pH and pOH is equal to 14.00 for *any* aqueous solution at 25°C by taking the negative logarithm of both sides of [Equation 16.7](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s02-eq04):

(src-averill-1-0-ch16-s01-s03-eq05)=

Equation 16.13

$$\begin{aligned}
{- \log K_{\text{w}}} & {= - \log(\lbrack\text{H}_{3}\text{O}^{+}\rbrack\lbrack\text{OH}^{-}\rbrack)} \\
{\text{p}K_{\text{w}}} & {= ( - \log\lbrack\text{H}_{3}\text{O}^{+}\rbrack) + ( - \log\lbrack\text{OH}^{-}\rbrack)} \\
{\text{p}K_{\text{w}}} & {= \text{pH} + \text{pOH}}
\end{aligned}$$

Thus at any temperature, pH + pOH = p*K*<sub>w</sub>, so at 25°C, where *K*<sub>w</sub> = 1.0 × 10<sup>−14</sup>, pH + pOH = 14.00. More generally, the pH of any neutral solution is half of the p*K*<sub>w</sub> at that temperature. The relationship among pH, pOH, and the acidity or basicity of a solution is summarized graphically in [Figure 16.1 \"The Inverse Relationship between the pH and pOH Scales\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s03-f01) over the common pH range of 0 to 14. Notice the inverse relationship between the pH and pOH scales.

````````````{important} Note the Pattern

For any neutral solution, pH + pOH = 14.00 (at 25°C) and $\text{pH} = \frac{1}{2}\text{p}K_{\text{w}}\text{.}$

````````````

(src-averill-1-0-ch16-s01-s03-f01)=

Figure 16.1 The Inverse Relationship between the pH and pOH Scales

![Figure 16.1 The Inverse Relationship between the pH and pOH Scales](/images/section_20/4d72bb2e90588a73f5bba9314bdf1abb.avif)

As pH decreases, \[H<sup>+</sup>\] and the acidity increase. As pOH increases, \[OH<sup>−</sup>\] and the basicity decrease. Common substances have pH values that range from extremely acidic to extremely basic.

### Example 1

The *K*<sub>w</sub> for water at 100°C is 4.99 × 10<sup>−13</sup>. Calculate p*K*<sub>w</sub> for water at this temperature and the pH and the pOH for a neutral aqueous solution at 100°C. Report pH and pOH values to two decimal places.

**Given:** *K* <sub>w</sub>

**Asked for:** p*K*<sub>w</sub>, pH, and pOH

**Strategy:**

**A** Calculate p*K*<sub>w</sub> by taking the negative logarithm of *K*<sub>w</sub>.

**B** For a neutral aqueous solution, \[H<sub>3</sub>O<sup>+</sup>\] = \[OH<sup>−</sup>\]. Use this relationship and [Equation 16.7](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s02-eq04) to calculate \[H<sub>3</sub>O<sup>+</sup>\] and \[OH<sup>−</sup>\]. Then determine the pH and the pOH for the solution.

**Solution:**

**A** Because p*K*<sub>w</sub> is the negative logarithm of *K*<sub>w</sub>, we can write

p*K*<sub>w</sub> = −log *K*<sub>w</sub> = −log(4.99 × 10<sup>−13</sup>) = 12.302

The answer is reasonable: *K*<sub>w</sub> is between 10<sup>−13</sup> and 10<sup>−12</sup>, so p*K*<sub>w</sub> must be between 12 and 13.

**B** [Equation 16.7](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s02-eq04) shows that *K*<sub>w</sub> = \[H<sub>3</sub>O<sup>+</sup>\]\[OH<sup>−</sup>\]. Because \[H<sub>3</sub>O<sup>+</sup>\] = \[OH<sup>−</sup>\] in a neutral solution, we can let *x* = \[H<sub>3</sub>O<sup>+</sup>\] = \[OH<sup>−</sup>\]:

$$\begin{aligned}
K_{\text{w}} & {= \lbrack\text{H}_{3}\text{O}^{+}\rbrack\lbrack\text{OH}^{-}\rbrack = (x)(x) = x^{2}} \\
x & {= \sqrt{K_{\text{w}}} = \sqrt{4.99 \times 10^{- 13}} = 7.06 \times 10^{- 7}\text{~M}}
\end{aligned}$$

Because *x* is equal to both \[H<sub>3</sub>O<sup>+</sup>\] and \[OH<sup>−</sup>\],

pH = pOH = −log(7.06 × 10<sup>−7</sup>) = 6.15 (to two decimal places)

We could obtain the same answer more easily (without using logarithms) by using the p*K*<sub>w</sub>. In this case, we know that p*K*<sub>w</sub> = 12.302, and from [Equation 16.13](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s03-eq05), we know that p*K*<sub>w</sub> = pH + pOH. Because pH = pOH in a neutral solution, we can use [Equation 16.13](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s03-eq05) directly, setting pH = pOH = *y*. Solving to two decimal places we obtain the following:

$$\begin{aligned}
{\text{p}K_{\text{w}}} & {= \text{pH} + \text{pOH} = y + y = 2y} \\
y & {= \frac{\text{p}K_{\text{w}}}{2} = \frac{12.302}{2} = 6.15 = \text{pH} = \text{pOH}}
\end{aligned}$$

Exercise

Humans maintain an internal temperature of about 37°C. At this temperature, *K*<sub>w</sub> = 3.55 × 10<sup>−14</sup>. Calculate p*K*<sub>w</sub> and the pH and the pOH of a neutral solution at 37°C. Report pH and pOH values to two decimal places.

**Answer:** p*K*<sub>w</sub> = 13.45 pH = pOH = 6.73

````````````{important} Summary

Water is **amphiprotic**: it can act as an acid by donating a proton to a base to form the hydroxide ion, or as a base by accepting a proton from an acid to form the hydronium ion (H<sub>3</sub>O<sup>+</sup>). The *autoionization* of liquid water produces OH<sup>−</sup> and H<sub>3</sub>O<sup>+</sup> ions. The equilibrium constant for this reaction is called the **ion-product constant of liquid water (***K*<sub>**w**</sub>**)** and is defined as *K*<sub>w</sub> = \[H<sub>3</sub>O<sup>+</sup>\]\[OH<sup>−</sup>\]. At 25°C, *K*<sub>w</sub> is 1.01 × 10<sup>−14</sup>; hence pH + pOH = p*K*<sub>w</sub> = 14.00.

````````````

````````````{important} Key Takeaway

- For any neutral solution, pH + pOH = 14.00 (at 25°C) and pH = 1/2 p*K*<sub>w</sub>.

````````````

````````````{important} Key Equations

**Ion-product constant of liquid water**

[Equation 16.7](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s02-eq04): *K*<sub>w</sub> = \[H<sub>3</sub>O<sup>+</sup>\]\[OH<sup>−</sup>\]

**Definition of pH**

[Equation 16.9](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s03-eq01): pH = −log<sub>10</sub>\[H<sup>+</sup>\]

[Equation 16.10](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s03-eq02): \[H<sup>+</sup>\] = 10<sup>−pH</sup>

**Definition of pOH**

[Equation 16.11](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s03-eq03): pOH = −log<sub>10</sub>\[OH<sup>+</sup>\]

[Equation 16.12](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s03-eq04): \[OH<sup>−</sup>\] = 10<sup>−pOH</sup>

**Relationship among pH, pOH, and p** *K* **<sub>w</sub>**

[Equation 16.13](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s03-eq05): p*K*<sub>w</sub>= pH + pOH

````````````

### Conceptual Problems

1.  What is the relationship between the value of the equilibrium constant for the autoionization of liquid water and the tabulated value of the ion-product constant of liquid water (*K*<sub>w</sub>)?

2.  The density of liquid water decreases as the temperature increases from 25°C to 50°C. Will this effect cause *K*<sub>w</sub> to increase or decrease? Why?

3.  Show that water is amphiprotic by writing balanced chemical equations for the reactions of water with HNO<sub>3</sub> and NH<sub>3</sub>. In which reaction does water act as the acid? In which does it act as the base?

4.  Write a chemical equation for each of the following.

    1.  Nitric acid is added to water.
    2.  Potassium hydroxide is added to water.
    3.  Calcium hydroxide is added to water.
    4.  Sulfuric acid is added to water.

5.  Show that *K* for the sum of the following reactions is equal to *K*<sub>w</sub>.

    1.  $\left. \text{HMnO}_{4}\text{(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{MnO}_{4}{}^{-}\text{(aq)} \right.$
    2.  $\left. \text{MnO}_{4}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{HMnO}_{4}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$

### Answers

1.   

    *K*<sub>auto</sub> = \[H<sub>3</sub>O<sup>+</sup>\]\[OH<sup>−</sup>\]/\[H<sub>2</sub>O\]<sup>2</sup> *K*<sub>w</sub> = \[H<sub>3</sub>O<sup>+</sup>\]\[OH<sup>−</sup>\] = *K*<sub>auto</sub>\[H<sub>2</sub>O\]<sup>2</sup>

2.  

3.  H<sub>2</sub>O(l) + HNO<sub>3</sub>(g) → H<sub>3</sub>O<sup>+</sup>(aq) + NO<sub>3</sub><sup>−</sup>(aq); water is the base H<sub>2</sub>O(l) + NH<sub>3</sub>(g) → OH<sup>−</sup>(aq) + NH<sub>4</sub><sup>−</sup>(aq); water is the acid

4.  

5.  

### Numerical Problems

1.  The autoionization of sulfuric acid can be described by the following chemical equation:

    $$\begin{array}{l}
    \left. \text{H}_{2}\text{SO}_{4}\text{(l)} + \text{H}_{2}\text{SO}_{4}\text{(l)}\rightleftharpoons \right. \\
    {\quad\text{H}_{3}\text{SO}_{4}{}^{+}\text{(soln)} + \text{HSO}_{4}{}^{-}\text{(soln)}}
    \end{array}$$

    At 25°C, *K* = 3 × 10<sup>−4</sup>. Write an equilibrium constant expression for $K_{\text{H}_{2}\text{SO}_{4}}$ that is analogous to *K*<sub>w</sub>. The density of H<sub>2</sub>SO<sub>4</sub> is 1.8 g/cm<sup>3</sup> at 25°C. What is the concentration of H<sub>3</sub>SO<sub>4</sub><sup>+</sup>? What fraction of H<sub>2</sub>SO<sub>4</sub> is ionized?

2.  An aqueous solution of a substance is found to have \[H<sub>3</sub>O\]<sup>+</sup> = 2.48 × 10<sup>−8</sup> M. Is the solution acidic, neutral, or basic?

3.  The pH of a solution is 5.63. What is its pOH? What is the \[OH<sup>−</sup>\]? Is the solution acidic or basic?

4.  State whether each solution is acidic, neutral, or basic.

    1.  \[H<sub>3</sub>O<sup>+</sup>\] = 8.6 × 10<sup>−3</sup> M
    2.  \[H<sub>3</sub>O<sup>+</sup>\] = 3.7 × 10<sup>−9</sup> M
    3.  \[H<sub>3</sub>O<sup>+</sup>\] = 2.1 × 10<sup>−7</sup> M
    4.  \[H<sub>3</sub>O<sup>+</sup>\] = 1.4 × 10<sup>−6</sup> M

5.  Calculate the pH and the pOH of each solution.

    1.  0.15 M HBr
    2.  0.03 M KOH
    3.  2.3 × 10<sup>−3</sup> M HNO<sub>3</sub>
    4.  9.78 × 10<sup>−2</sup> M NaOH
    5.  0.00017 M HCl
    6.  5.78 M HI

6.  Calculate the pH and the pOH of each solution.

    1.  25.0 mL of 2.3 × 10<sup>−2</sup> M HCl, diluted to 100 mL
    2.  5.0 mL of 1.87 M NaOH, diluted to 125 mL
    3.  5.0 mL of 5.98 M HCl added to 100 mL of water
    4.  25.0 mL of 3.7 M HNO<sub>3</sub> added to 250 mL of water
    5.  35.0 mL of 0.046 M HI added to 500 mL of water
    6.  15.0 mL of 0.0087 M KOH added to 250 mL of water.

7.  The pH of stomach acid is approximately 1.5. What is the \[H<sup>+</sup>\]?

8.  Given the pH values in parentheses, what is the \[H<sup>+</sup>\] of each solution?

    1.  household bleach (11.4)
    2.  milk (6.5)
    3.  orange juice (3.5)
    4.  seawater (8.5)
    5.  tomato juice (4.2)

9.  A reaction requires the addition of 250.0 mL of a solution with a pH of 3.50. What mass of HCl (in milligrams) must be dissolved in 250 mL of water to produce a solution with this pH?

10. If you require 333 mL of a pH 12.50 solution, how would you prepare it using a 0.500 M sodium hydroxide stock solution?

### Answers

1.  $K_{\text{H}_{2}\text{SO}_{4}} = \lbrack\text{H}_{3}\text{SO}_{4}{}^{+}\rbrack\lbrack\text{HSO}_{4}{}^{-}\rbrack = K{\lbrack\text{H}_{2}\text{SO}_{4}\rbrack}^{2}\text{;}$

    \[H<sub>3</sub>SO<sub>4</sub><sup>+</sup>\] = 0.3 M; the fraction ionized is 0.02.

2.  

3.  pOH = 8.37; \[OH<sup>−</sup>\] = 4.3 × 10<sup>−9</sup> M; acidic

4.  

5.  1.  pH = 0.82; pOH = 13.18
    2.  pH = 12.5; pOH = 1.5
    3.  pH = 2.64; pOH = 11.36
    4.  pH = 12.990; pOH = 1.010
    5.  pH = 3.77; pOH = 10.23
    6.  pH = −0.762; pOH = 14.762

6.  

7.  

8.  

9.  2.9 mg HCl

10. 

(src-averill-1-0-ch16-s02)=

## 16.2 A Qualitative Description of Acid--Base Equilibriums

````````````{note} Learning Objectives

1.  To understand the concept of conjugate acid--base pairs.
2.  To know the relationship between acid or base strength and the magnitude of *K*<sub>a</sub>, *K*<sub>b</sub>, p*K*<sub>a</sub>, and p*K*<sub>b</sub>.
3.  To understand the leveling effect.

````````````

We now turn our attention to acid--base reactions to see how the concepts of chemical equilibrium and equilibrium constants can deepen our understanding of this kind of chemical behavior. We begin with a qualitative description of acid--base equilibriums in terms of the Brønsted--Lowry model and then proceed to a quantitative description in [Section 16.4 \"Quantitative Aspects of Acid--Base Equilibriums\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04).

### Conjugate Acid--Base Pairs

We discussed the concept of conjugate acid--base pairs in [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04), using the reaction of ammonia, the base, with water, the acid, as an example. In aqueous solutions, acids and bases can be defined in terms of the transfer of a proton from an acid to a base. Thus for every acidic species in an aqueous solution, there exists a species derived from the acid by the loss of a proton. These two species that differ by only a proton constitute a conjugate acid--base pair[^chem-3]. For example, in the reaction of HCl with water ([Equation 16.1](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s01-eq01)), HCl, the *parent acid*, donates a proton to a water molecule, the *parent base*, thereby forming Cl<sup>−</sup>. Thus HCl and Cl<sup>−</sup> constitute a conjugate acid--base pair. By convention, we always write a conjugate acid--base pair as the acid followed by its conjugate base. In the reverse reaction, the Cl<sup>−</sup> ion in solution acts as a base to accept a proton from H<sub>3</sub>O<sup>+</sup>, forming H<sub>2</sub>O and HCl. Thus H<sub>3</sub>O<sup>+</sup> and H<sub>2</sub>O constitute a second conjugate acid--base pair. In general, any acid--base reaction must contain *two* conjugate acid--base pairs, which in this case are HCl/Cl<sup>−</sup> and H<sub>3</sub>O<sup>+</sup>/H<sub>2</sub>O.

````````````{important} Note the Pattern

All acid--base reactions contain *two* conjugate acid--base pairs.

````````````

![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/13307049a0af1fc2a8588ee638396963.avif)

Similarly, in the reaction of acetic acid with water, acetic acid donates a proton to water, which acts as the base. In the reverse reaction, H<sub>3</sub>O<sup>+</sup> is the acid that donates a proton to the acetate ion, which acts as the base. Once again, we have two conjugate acid--base pairs: the parent acid and its conjugate base (CH<sub>3</sub>CO<sub>2</sub>H/CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>) and the parent base and its conjugate acid (H<sub>3</sub>O<sup>+</sup>/H<sub>2</sub>O).

![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/0976fc4b1971263ab1f1bf651617f1a6.avif)

In the reaction of ammonia with water to give ammonium ions and hydroxide ions ([Equation 16.3](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-s01-eq03)), ammonia acts as a base by accepting a proton from a water molecule, which in this case means that water is acting as an acid. In the reverse reaction, an ammonium ion acts as an acid by donating a proton to a hydroxide ion, and the hydroxide ion acts as a base. The conjugate acid--base pairs for this reaction are NH<sub>4</sub><sup>+</sup>/NH<sub>3</sub> and H<sub>2</sub>O/OH<sup>−</sup>. Some common conjugate acid--base pairs are shown in [Figure 16.2 \"The Relative Strengths of Some Common Conjugate Acid--Base Pairs\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s01-f01).

![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/d74ff3bb2b8f11ddd4804cc71e8fcb32.avif)

(src-averill-1-0-ch16-s02-s01-f01)=

Figure 16.2 The Relative Strengths of Some Common Conjugate Acid--Base Pairs

![Figure 16.2 The Relative Strengths of Some Common Conjugate Acid--Base Pairs](/images/section_20/eec51e5746bb3b13108029410ecf1f45.avif)

The strongest acids are at the bottom left, and the strongest bases are at the top right. The conjugate base of a strong acid is a very weak base, and, conversely, the conjugate acid of a strong base is a very weak acid.

### Acid--Base Equilibrium Constants: *K*<sub>a</sub>, *K*<sub>b</sub>, p*K*<sub>a</sub>, and p*K*<sub>b</sub>

The magnitude of the equilibrium constant for an ionization reaction can be used to determine the relative strengths of acids and bases. For example, the general equation for the ionization of a weak acid in water, where HA is the parent acid and A<sup>−</sup> is its conjugate base, is as follows:

Equation 16.14

$$\left. \text{HA(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{H}_{3}\text{O}^{+}\text{(aq)} + \text{A}^{-}\text{(aq)} \right.$$

The equilibrium constant for this dissociation is as follows:

(src-averill-1-0-ch16-s02-s02-eq02)=

Equation 16.15

$$K = \frac{\lbrack\text{H}_{3}\text{O}^{+}\rbrack\lbrack\text{A}^{-}\rbrack}{\lbrack\text{H}_{2}\text{O}\rbrack\lbrack\text{HA]}}$$

As we noted earlier, the concentration of water is essentially constant for all reactions in aqueous solution, so \[H<sub>2</sub>O\] in [Equation 16.15](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq02) can be incorporated into a new quantity, the acid ionization constant (*K*<sub>a</sub>)[^chem-4], also called the *acid dissociation constant*:

(src-averill-1-0-ch16-s02-s02-eq03)=

Equation 16.16

$$K_{\text{a}} = K\lbrack\text{H}_{2}\text{O}\rbrack = \frac{\lbrack\text{H}_{3}\text{O}^{+}\rbrack\lbrack\text{A}^{-}\rbrack}{\text{[HA]}}$$

Thus the numerical values of *K* and *K*<sub>a</sub> differ by the concentration of water (55.3 M). Again, for simplicity, H<sub>3</sub>O<sup>+</sup> can be written as H<sup>+</sup> in [Equation 16.16](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq03). Keep in mind, though, that free H<sup>+</sup> does not exist in aqueous solutions and that a proton is transferred to H<sub>2</sub>O in all acid ionization reactions to form H<sub>3</sub>O<sup>+</sup>. The larger the *K*<sub>a</sub>, the stronger the acid and the higher the H<sup>+</sup> concentration at equilibrium.[^chem-5] The values of *K*<sub>a</sub> for a number of common acids are given in [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01).

(src-averill-1-0-ch16-s02-s02-t01)=

Table 16.2 Values of *K*<sub>a</sub>, p*K*<sub>a</sub>, *K*<sub>b</sub>, and p*K*<sub>b</sub> for Selected Acids (HA) and Their Conjugate Bases (A<sup>−</sup>)

````````{list-table}
:header-rows: 1

- - Acid
  - HA
  - *K* <sub>a</sub>
  - p*K*<sub>a</sub>
  - A<sup>−</sup>
  - *K* <sub>b</sub>
  - p*K*<sub>b</sub>
- - hydroiodic acid
  - HI
  - 2 × 10<sup>9</sup>
  - −9.3
  - I<sup>−</sup>
  - 5.5 × 10<sup>−24</sup>
  - 23.26
- - sulfuric acid (1)\*
  - H<sub>2</sub>SO<sub>4</sub>
  - 1 × 10<sup>2</sup>
  - −2.0
  - HSO<sub>4</sub><sup>−</sup>
  - 1 × 10<sup>−16</sup>
  - 16.0
- - nitric acid
  - HNO<sub>3</sub>
  - 2.3 × 10<sup>1</sup>
  - −1.37
  - NO<sub>3</sub><sup>−</sup>
  - 4.3 × 10<sup>−16</sup>
  - 15.37
- - hydronium ion
  - H<sub>3</sub>O<sup>+</sup>
  - 1.0
  - 0.00
  - H<sub>2</sub>O
  - 1.0 × 10<sup>−14</sup>
  - 14.00
- - sulfuric acid (2)\*
  - HSO<sub>4</sub><sup>−</sup>
  - 1.0 × 10<sup>−2</sup>
  - 1.99
  - SO<sub>4</sub><sup>2−</sup>
  - 9.8 × 10<sup>−13</sup>
  - 12.01
- - hydrofluoric acid
  - HF
  - 6.3 × 10<sup>−4</sup>
  - 3.20
  - F<sup>−</sup>
  - 1.6 × 10<sup>−11</sup>
  - 10.80
- - nitrous acid
  - HNO<sub>2</sub>
  - 5.6 × 10<sup>−4</sup>
  - 3.25
  - NO<sub>2</sub><sup>−</sup>
  - 1.8 × 10<sup>−11</sup>
  - 10.75
- - formic acid
  - HCO<sub>2</sub>H
  - 1.78 × 10<sup>−4</sup>
  - 3.750
  - HCO<sub>2</sub><sup>−</sup>
  - 5.6 × 10<sup>−11</sup>
  - 10.25
- - benzoic acid
  - C<sub>6</sub>H<sub>5</sub>CO<sub>2</sub>H
  - 6.3 × 10<sup>−5</sup>
  - 4.20
  - C<sub>6</sub>H<sub>5</sub>CO<sub>2</sub><sup>−</sup>
  - 1.6 × 10<sup>−10</sup>
  - 9.80
- - acetic acid
  - CH<sub>3</sub>CO<sub>2</sub>H
  - 1.7 × 10<sup>−5</sup>
  - 4.76
  - CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>
  - 5.8 × 10<sup>−10</sup>
  - 9.24
- - pyridinium ion
  - C<sub>5</sub>H<sub>5</sub>NH<sup>+</sup>
  - 5.9 × 10<sup>−6</sup>
  - 5.23
  - C<sub>5</sub>H<sub>5</sub>N
  - 1.7 × 10<sup>−9</sup>
  - 8.77
- - hypochlorous acid
  - HOCl
  - 4.0 × 10<sup>−8</sup>
  - 7.40
  - OCl<sup>−</sup>
  - 2.5 × 10<sup>−7</sup>
  - 6.60
- - hydrocyanic acid
  - HCN
  - 6.2 × 10<sup>−10</sup>
  - 9.21
  - CN<sup>−</sup>
  - 1.6 × 10<sup>−5</sup>
  - 4.79
- - ammonium ion
  - NH<sub>4</sub><sup>+</sup>
  - 5.6 × 10<sup>−10</sup>
  - 9.25
  - NH<sub>3</sub>
  - 1.8 × 10<sup>−5</sup>
  - 4.75
- - water
  - H<sub>2</sub>O
  - 1.0 × 10<sup>−14</sup>
  - 14.00
  - OH<sup>−</sup>
  - 1.00
  - 0.00
- - acetylene
  - C<sub>2</sub>H<sub>2</sub>
  - 1 × 10<sup>−26</sup>
  - 26.0
  - HC<sub>2</sub><sup>−</sup>
  - 1 × 10<sup>12</sup>
  - −12.0
- - ammonia
  - NH<sub>3</sub>
  - 1 × 10<sup>−35</sup>
  - 35.0
  - NH<sub>2</sub><sup>−</sup>
  - 1 × 10<sup>21</sup>
  - −21.0
- - \*The number in parentheses indicates the ionization step referred to for a polyprotic acid.
  - \*The number in parentheses indicates the ionization step referred to for a polyprotic acid.
  - \*The number in parentheses indicates the ionization step referred to for a polyprotic acid.
  - \*The number in parentheses indicates the ionization step referred to for a polyprotic acid.
  - \*The number in parentheses indicates the ionization step referred to for a polyprotic acid.
  - \*The number in parentheses indicates the ionization step referred to for a polyprotic acid.
  - \*The number in parentheses indicates the ionization step referred to for a polyprotic acid.

````````

Weak bases react with water to produce the hydroxide ion, as shown in the following general equation, where B is the parent base and BH<sup>+</sup> is its conjugate acid:

Equation 16.17

$$\left. \text{B(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{BH}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$$

The equilibrium constant for this reaction is the base ionization constant (*K*<sub>b</sub>)[^chem-6], also called the *base dissociation constant*:

(src-averill-1-0-ch16-s02-s02-eq05)=

Equation 16.18

$$K_{\text{b}} = K\lbrack\text{H}_{2}\text{O}\rbrack = \frac{\lbrack\text{BH}^{+}\rbrack\lbrack\text{OH}^{-}\rbrack}{\text{[B]}}$$

Once again, the concentration of water is constant, so it does not appear in the equilibrium constant expression; instead, it is included in the *K*<sub>b</sub>. The larger the *K*<sub>b</sub>, the stronger the base and the higher the OH<sup>−</sup> concentration at equilibrium. The values of *K*<sub>b</sub> for a number of common weak bases are given in [Table 16.3 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t02).

(src-averill-1-0-ch16-s02-s02-t02)=

Table 16.3 Values of *K*<sub>b</sub>, p*K*<sub>b</sub>, *K*<sub>a</sub>, and p*K*<sub>a</sub> for Selected Weak Bases (B) and Their Conjugate Acids (BH<sup>+</sup>)

````````{list-table}
:header-rows: 1

- - Base
  - B
  - *K* <sub>b</sub>
  - p*K*<sub>b</sub>
  - BH<sup>+</sup>
  - *K* <sub>a</sub>
  - p*K*<sub>a</sub>
- - hydroxide ion
  - OH<sup>−</sup>
  - 1.0
  - 0.00\*
  - H<sub>2</sub>O
  - 1.0 × 10<sup>−14</sup>
  - 14.00
- - phosphate ion
  - PO<sub>4</sub><sup>3−</sup>
  - 2.1 × 10<sup>−2</sup>
  - 1.68
  - HPO<sub>4</sub><sup>2−</sup>
  - 4.8 × 10<sup>−13</sup>
  - 12.32
- - dimethylamine
  - (CH<sub>3</sub>)<sub>2</sub>NH
  - 5.4 × 10<sup>−4</sup>
  - 3.27
  - (CH<sub>3</sub>)<sub>2</sub>NH<sub>2</sub><sup>+</sup>
  - 1.9 × 10<sup>−11</sup>
  - 10.73
- - methylamine
  - CH<sub>3</sub>NH<sub>2</sub>
  - 4.6 × 10<sup>−4</sup>
  - 3.34
  - CH<sub>3</sub>NH<sub>3</sub><sup>+</sup>
  - 2.2 × 10<sup>−11</sup>
  - 10.66
- - trimethylamine
  - (CH<sub>3</sub>)<sub>3</sub>N
  - 6.3 × 10<sup>−5</sup>
  - 4.20
  - (CH<sub>3</sub>)<sub>3</sub>NH<sup>+</sup>
  - 1.6 × 10<sup>−10</sup>
  - 9.80
- - ammonia
  - NH<sub>3</sub>
  - 1.8 × 10<sup>−5</sup>
  - 4.75
  - NH<sub>4</sub><sup>+</sup>
  - 5.6 × 10<sup>−10</sup>
  - 9.25
- - pyridine
  - C<sub>5</sub>H<sub>5</sub>N
  - 1.7 × 10<sup>−9</sup>
  - 8.77
  - C<sub>5</sub>H<sub>5</sub>NH<sup>+</sup>
  - 5.9 × 10<sup>−6</sup>
  - 5.23
- - aniline
  - C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub>
  - 7.4 × 10<sup>−10</sup>
  - 9.13
  - C<sub>6</sub>H<sub>5</sub>NH<sub>3</sub><sup>+</sup>
  - 1.3 × 10<sup>−5</sup>
  - 4.87
- - water
  - H<sub>2</sub>O
  - 1.0 × 10<sup>−14</sup>
  - 14.00
  - H<sub>3</sub>O<sup>+</sup>
  - 1.0\*
  - 0.00
- - \*As in [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01).
  - \*As in [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01).
  - \*As in [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01).
  - \*As in [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01).
  - \*As in [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01).
  - \*As in [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01).
  - \*As in [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01).

````````

There is a simple relationship between the magnitude of *K*<sub>a</sub> for an acid and *K*<sub>b</sub> for its conjugate base. Consider, for example, the ionization of hydrocyanic acid (HCN) in water to produce an acidic solution, and the reaction of CN<sup>−</sup> with water to produce a basic solution:

(src-averill-1-0-ch16-s02-s02-eq06)=

Equation 16.19

$$\left. \text{HCN(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{CN}^{-}\text{(aq)} \right.$$

(src-averill-1-0-ch16-s02-s02-eq07)=

Equation 16.20

$$\left. \text{CN}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{OH}^{-}\text{(aq)} + \text{HCN(aq)} \right.$$

The equilibrium constant expression for the ionization of HCN is as follows:

Equation 16.21

$$K_{\text{a}} = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{CN}^{-}\rbrack}{\text{[HCN]}}$$

The corresponding expression for the reaction of cyanide with water is as follows:

Equation 16.22

$$K_{\text{b}} = \frac{\lbrack\text{OH}^{-}\rbrack\text{[HCN]}}{\lbrack\text{CN}^{-}\rbrack}$$

If we add [Equation 16.19](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq06) and [Equation 16.20](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq07), we obtain the following (recall from [Chapter 15 \"Chemical Equilibrium\"](/chapters/ch-15-chemical-equilibrium.md#src-averill-1-0-ch15) that the equilibrium constant for the *sum* of two reactions is the *product* of the equilibrium constants for the individual reactions):

$$\begin{array}{rc}
\left. \cancel{\text{HCN}}\text{(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \cancel{\text{CN}^{-}\text{(aq)}} \right. & {K_{\text{a}} = \lbrack\text{H}^{+}\rbrack\cancel{\lbrack\text{CN}^{-}\rbrack}\text{/}\cancel{\text{[HCN]}}} \\
\left. \cancel{\text{CN}^{-}\text{(aq)}} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{OH}^{-}\text{(aq)} + \cancel{\text{HCN(aq)}} \right. & {K_{\text{b}} = \lbrack\text{OH}^{-}\rbrack\cancel{\text{[HCN]}}\text{/}\cancel{\lbrack\text{CN}^{-}\rbrack}} \\
\left. \text{H}_{2}\text{O(l)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right. & {K = K_{\text{a}} \times K_{\text{b}} = \lbrack\text{H}^{+}\rbrack\lbrack\text{OH}^{-}\rbrack}
\end{array}$$

In this case, the sum of the reactions described by *K*<sub>a</sub> and *K*<sub>b</sub> is the equation for the autoionization of water, and the product of the two equilibrium constants is *K*<sub>w</sub>:

(src-averill-1-0-ch16-s02-s02-eq10)=

Equation 16.23

*K*<sub>a</sub>*K*<sub>b</sub> = *K*<sub>w</sub>

Thus if we know either *K*<sub>a</sub> for an acid or *K*<sub>b</sub> for its conjugate base, we can calculate the other equilibrium constant for any conjugate acid--base pair.

Just as with pH, pOH, and p*K*<sub>w</sub>, we can use negative logarithms to avoid exponential notation in writing acid and base ionization constants, by defining p*K*<sub>a</sub> as follows:

(src-averill-1-0-ch16-s02-s02-eq11)=

Equation 16.24

p*K*<sub>a</sub> = −log<sub>10</sub>*K*<sub>a</sub>

(src-averill-1-0-ch16-s02-s02-eq12)=

Equation 16.25

$$K_{\text{a}} = 10^{- \text{p}K_{\text{a}}}$$

and p*K*<sub>b</sub> as

(src-averill-1-0-ch16-s02-s02-eq13)=

Equation 16.26

p*K*<sub>b</sub> = −log<sub>10</sub>*K*<sub>b</sub>

(src-averill-1-0-ch16-s02-s02-eq14)=

Equation 16.27

$$K_{\text{b}} = 10^{- \text{p}K_{\text{b}}}$$

Similarly, [Equation 16.23](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq10), which expresses the relationship between *K*<sub>a</sub> and *K*<sub>b</sub>, can be written in logarithmic form as follows:

(src-averill-1-0-ch16-s02-s02-eq15)=

Equation 16.28

p*K*<sub>a</sub> + p*K*<sub>b</sub> = p*K*<sub>w</sub>

At 25°C, this becomes

(src-averill-1-0-ch16-s02-s02-eq16)=

Equation 16.29

p*K*<sub>a</sub> + p*K*<sub>b</sub> = 14.00

The values of p*K*<sub>a</sub> and p*K*<sub>b</sub> are given for several common acids and bases in [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01) and [Table 16.3 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t02), respectively, and a more extensive set of data is provided in [Chapter 27 \"Appendix C: Dissociation Constants and p\"](/appendices/appendix-c-dissociation-consta.md#src-averill-1-0-ch96appc) and [Chapter 28 \"Appendix D: Dissociation Constants and p\"](/appendices/appendix-d-dissociation-consta.md#src-averill-1-0-ch96appd). Because of the use of negative logarithms, smaller values of p*K*<sub>a</sub> correspond to larger acid ionization constants and hence stronger acids. For example, nitrous acid (HNO<sub>2</sub>), with a p*K*<sub>a</sub> of 3.25, is about a 1000 times stronger acid than hydrocyanic acid (HCN), with a p*K*<sub>a</sub> of 9.21. Conversely, smaller values of p*K*<sub>b</sub> correspond to larger base ionization constants and hence stronger bases.

The relative strengths of some common acids and their conjugate bases are shown graphically in [Figure 16.2 \"The Relative Strengths of Some Common Conjugate Acid--Base Pairs\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s01-f01). The conjugate acid--base pairs are listed in order (from top to bottom) of increasing acid strength, which corresponds to decreasing values of p*K*<sub>a</sub>. This order corresponds to decreasing strength of the conjugate base or increasing values of p*K*<sub>b</sub>. At the bottom left of [Figure 16.2 \"The Relative Strengths of Some Common Conjugate Acid--Base Pairs\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s01-f01) are the common strong acids; at the top right are the most common strong bases. Notice the inverse relationship between the strength of the parent acid and the strength of the conjugate base. Thus the conjugate base of a strong acid is a very weak base, and the conjugate base of a very weak acid is a strong base.

````````````{important} Note the Pattern

The conjugate base of a strong acid is a weak base and vice versa.

````````````

We can use the relative strengths of acids and bases to predict the direction of an acid--base reaction by following a single rule: *an acid--base equilibrium always favors the side with the weaker acid and base, as indicated by these arrows*:

![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/bd4db789e7fecd8a05a4f274ad96b6f6.avif)

In an acid--base reaction, the proton always reacts with the stronger base.

For example, hydrochloric acid is a strong acid that ionizes essentially completely in dilute aqueous solution to produce H<sub>3</sub>O<sup>+</sup> and Cl<sup>−</sup>; only negligible amounts of HCl molecules remain undissociated. Hence the ionization equilibrium lies virtually all the way to the right, as represented by a single arrow:

Equation 16.30

$$\left. \text{HCl(aq)}\text{~+~}\text{H}_{2}\text{O(l)}\rightarrow\text{H}_{3}\text{O}^{+}\text{(aq)} + \text{Cl}^{-}\text{(aq)} \right.$$

In contrast, acetic acid is a weak acid, and water is a weak base. Consequently, aqueous solutions of acetic acid contain mostly acetic acid molecules in equilibrium with a small concentration of H<sub>3</sub>O<sup>+</sup> and acetate ions, and the ionization equilibrium lies far to the left, as represented by these arrows:

Figure 16.3

![Chemical equilibrium: CH₃CO₂H(aq) + H₂O(l) ⇌ H₃O⁺(aq) + CH₃CO₂⁻(aq), with the longer arrow pointing left.](/images/section_20/d98649471847a012b4ccef5481f06775.avif)

 

Similarly, in the reaction of ammonia with water, the hydroxide ion is a strong base, and ammonia is a weak base, whereas the ammonium ion is a stronger acid than water. Hence this equilibrium also lies to the left:

Figure 16.4

![Chemical equilibrium: H₂O(l) + NH₃(aq) ⇌ NH₄⁺(aq) + OH⁻(aq), with the longer arrow pointing left.](/images/section_20/1418edf1ed4c6e6213e768b770d4280b.avif)

 

````````````{important} Note the Pattern

All acid--base equilibriums favor the side with the weaker acid and base. Thus the proton is bound to the stronger base.

````````````

### Example 2

1.  Calculate *K*<sub>b</sub> and p*K*<sub>b</sub> of the butyrate ion (CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CO<sub>2</sub><sup>−</sup>). The p*K*<sub>a</sub> of butyric acid at 25°C is 4.83. Butyric acid is responsible for the foul smell of rancid butter.
2.  Calculate *K*<sub>a</sub> and p*K*<sub>a</sub> of the dimethylammonium ion \[(CH<sub>3</sub>)<sub>2</sub>NH<sub>2</sub><sup>+</sup>\]. The base ionization constant *K*<sub>b</sub> of dimethylamine \[(CH<sub>3</sub>)<sub>2</sub>NH\] is 5.4 × 10<sup>−4</sup> at 25°C.

**Given:** p*K*<sub>a</sub> and *K*<sub>b</sub>

**Asked for:** corresponding *K*<sub>b</sub> and p*K*<sub>b</sub>, *K*<sub>a</sub> and p*K*<sub>a</sub>

**Strategy:**

The constants *K*<sub>a</sub> and *K*<sub>b</sub> are related as shown in [Equation 16.23](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq10). The p*K*<sub>a</sub> and p*K*<sub>b</sub> for an acid and its conjugate base are related as shown in [Equation 16.28](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq15) and [Equation 16.29](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq16). Use the relationships p*K* = −log *K* and *K* = 10<sup>−p*K*</sup> ([Equation 16.24](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq11) and [Equation 16.26](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq13)) to convert between *K*<sub>a</sub> and p*K*<sub>a</sub> or *K*<sub>b</sub> and p*K*<sub>b</sub>.

**Solution:**

1.  We are given the p*K*<sub>a</sub> for butyric acid and asked to calculate the *K*<sub>b</sub> and the p*K*<sub>b</sub> for its conjugate base, the butyrate ion. Because the p*K*<sub>a</sub> value cited is for a temperature of 25°C, we can use [Equation 16.29](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq16): p*K*<sub>a</sub> + p*K*<sub>b</sub> = p*K*<sub>w</sub> = 14.00. Substituting the p*K*<sub>a</sub> and solving for the p*K*<sub>b</sub>,

    $$\begin{aligned}
    {4.83 + \text{p}K_{\text{b}}} & {= 14.00} \\
    {\text{p}K_{b}} & {= 14.00 - 4.83 = 9.17}
    \end{aligned}$$

    Because p*K*<sub>b</sub> = −log *K*<sub>b</sub>, *K*<sub>b</sub> is 10<sup>−9.17</sup> = 6.8 × 10<sup>−10</sup>.

2.  In this case, we are given *K*<sub>b</sub> for a base (dimethylamine) and asked to calculate *K*<sub>a</sub> and p*K*<sub>a</sub> for its conjugate acid, the dimethylammonium ion. Because the initial quantity given is *K*<sub>b</sub> rather than p*K*<sub>b</sub>, we can use [Equation 16.23](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq10): *K*<sub>a</sub>*K*<sub>b</sub> = *K*<sub>w</sub>. Substituting the values of *K*<sub>b</sub> and *K*<sub>w</sub> at 25°C and solving for *K*<sub>a</sub>,

    $$\begin{aligned}
    {K_{\text{a}}(5.4 \times 10^{- 4})} & {= 1.01 \times 10^{- 14}} \\
    K_{\text{a}} & {= 1.9 \times 10^{- 11}}
    \end{aligned}$$

    Because p*K*<sub>a</sub> = −log *K*<sub>a</sub>, we have p*K*<sub>a</sub> = −log(1.9 × 10<sup>−11</sup>) = 10.72. We could also have converted *K*<sub>b</sub> to p*K*<sub>b</sub> to obtain the same answer:

    $$\begin{aligned}
    {\text{p}K_{\text{b}}} & {= - \log(5.4 \times 10^{- 4}) = 3.27} \\
    {\text{p}K_{\text{a}} + \text{p}K_{\text{b}}} & {= 14.00} \\
    {\text{p}K_{\text{a}}} & {= 10.73} \\
    K_{\text{a}} & {= 10^{- \text{p}K_{\text{a}}} = 10^{- 10.73} = 1.9 \times 10^{- 11}}
    \end{aligned}$$

    If we are given any one of these four quantities for an acid or a base (*K*<sub>a</sub>, p*K*<sub>a</sub>, *K*<sub>b</sub>, or p*K*<sub>b</sub>), we can calculate the other three.

Exercise

Lactic acid \[CH<sub>3</sub>CH(OH)CO<sub>2</sub>H\] is responsible for the pungent taste and smell of sour milk; it is also thought to produce soreness in fatigued muscles. Its p*K*<sub>a</sub> is 3.86 at 25°C. Calculate *K*<sub>a</sub> for lactic acid and p*K*<sub>b</sub> and *K*<sub>b</sub> for the lactate ion.

**Answer:** *K*<sub>a</sub> = 1.4 × 10<sup>−4</sup> for lactic acid; p*K*<sub>b</sub> = 10.14 and *K*<sub>b</sub> = 7.2 × 10<sup>−11</sup> for the lactate ion

### Solutions of Strong Acids and Bases: The Leveling Effect

You will notice in [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01) that acids like H<sub>2</sub>SO<sub>4</sub> and HNO<sub>3</sub> lie *above* the hydronium ion, meaning that they have p*K*<sub>a</sub> values less than zero and are stronger acids than the H<sub>3</sub>O<sup>+</sup> ion.[^chem-7] In fact, all six of the common strong acids that we first encountered in [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04) have p*K*<sub>a</sub> values less than zero, which means that they have a greater tendency to lose a proton than does the H<sub>3</sub>O<sup>+</sup> ion. Conversely, the conjugate bases of these strong acids are weaker bases than water. Consequently, the proton-transfer equilibriums for these strong acids lie far to the right, and adding any of the common strong acids to water results in an essentially stoichiometric reaction of the acid with water to form a solution of the H<sub>3</sub>O<sup>+</sup> ion and the conjugate base of the acid.

Although *K*<sub>a</sub> for HI is about 10<sup>8</sup> greater than *K*<sub>a</sub> for HNO<sub>3</sub>, the reaction of either HI or HNO<sub>3</sub> with water gives an essentially stoichiometric solution of H<sub>3</sub>O<sup>+</sup> and I<sup>−</sup> or NO<sub>3</sub><sup>−</sup>. In fact, a 0.1 M aqueous solution of any strong acid actually contains 0.1 M H<sub>3</sub>O<sup>+</sup>, *regardless of the identity of the strong acid*. This phenomenon is called the leveling effect[^chem-8]: any species that is a stronger acid than the conjugate acid of water (H<sub>3</sub>O<sup>+</sup>) is leveled to the strength of H<sub>3</sub>O<sup>+</sup> in aqueous solution because H<sub>3</sub>O<sup>+</sup> is the strongest acid that can exist in equilibrium with water. Consequently, it is impossible to distinguish between the strengths of acids such as HI and HNO<sub>3</sub> in aqueous solution, and an alternative approach must be used to determine their relative acid strengths.

One method is to use a solvent such as anhydrous acetic acid. Because acetic acid is a stronger acid than water, it must also be a weaker base, with a lesser tendency to accept a proton than H<sub>2</sub>O. Measurements of the conductivity of 0.1 M solutions of both HI and HNO<sub>3</sub> in acetic acid show that HI is completely dissociated, but HNO<sub>3</sub> is only partially dissociated and behaves like a weak acid *in this solvent*. This result clearly tells us that HI is a stronger acid than HNO<sub>3</sub>. The relative order of acid strengths and approximate *K*<sub>a</sub> and p*K*<sub>a</sub> values for the strong acids at the top of [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01) were determined using measurements like this and different nonaqueous solvents.

````````````{important} Note the Pattern

In aqueous solutions, \[H<sub>3</sub>O<sup>+</sup>\] is the strongest acid and OH<sup>−</sup> is the strongest base that can exist in equilibrium with H<sub>2</sub>O.

````````````

The leveling effect applies to solutions of strong bases as well: In aqueous solution, any base stronger than OH<sup>−</sup> is leveled to the strength of OH<sup>−</sup> because OH<sup>−</sup> is the strongest base that can exist in equilibrium with water. Salts such as K<sub>2</sub>O, NaOCH<sub>3</sub> (sodium methoxide), and NaNH<sub>2</sub> (sodamide, or sodium amide), whose anions are the conjugate bases of species that would lie below water in [Table 16.3 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t02), are all strong bases that react essentially completely (and often violently) with water, accepting a proton to give a solution of OH<sup>−</sup> and the corresponding cation:

Equation 16.31

$$\left. \text{K}_{2}\text{O(s)} + \text{H}_{2}\text{O(l)}\rightarrow 2\text{OH}^{-}\text{(aq)} + 2\text{K}^{+}\text{(aq)} \right.$$

Equation 16.32

$$\left. \text{NaOCH}_{3}\text{(s)} + \text{H}_{2}\text{O(l)}\rightarrow\text{OH}^{-}\text{(aq)} + \text{Na}^{+}\text{(aq)} + \text{CH}_{3}\text{OH(aq)} \right.$$

Equation 16.33

$$\left. \text{NaNH}_{2}\text{(s)} + \text{H}_{2}\text{O(l)}\rightarrow\text{OH}^{-}\text{(aq)} + \text{Na}^{+}\text{(aq)} + \text{NH}_{3}\text{(aq)} \right.$$

Other examples that you may encounter are potassium hydride (KH) and organometallic compounds such as methyl lithium (CH<sub>3</sub>Li).

### Polyprotic Acids and Bases

As you learned in [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04), *polyprotic acids* such as H<sub>2</sub>SO<sub>4</sub>, H<sub>3</sub>PO<sub>4</sub>, and H<sub>2</sub>CO<sub>3</sub> contain more than one ionizable proton, and the protons are lost in a stepwise manner. The fully protonated species is always the strongest acid because it is easier to remove a proton from a neutral molecule than from a negatively charged ion. Thus acid strength decreases with the loss of subsequent protons, and, correspondingly, the p*K*<sub>a</sub> increases. Consider H<sub>2</sub>SO<sub>4</sub>, for example:

Figure 16.5

![Chemical equilibrium: H₂SO₄(aq) ⇌ HSO₄⁻(aq) + H⁺(aq), with the longer arrow pointing right and pKa = −2.](/images/section_20/3f2430dc46ca197d55635a0334f5ae11.avif)

 

Equation 16.34

$$\begin{array}{rc}
\left. \text{HSO}_{4}{}^{-}\text{(aq)}\rightleftharpoons\text{SO}_{4}{}^{2 -}\text{(aq)} + \text{H}^{+}\text{(aq)} \right. & {\text{p}K_{\text{a}} = 1.99}
\end{array}$$

The equilibrium in the first reaction lies far to the right, consistent with H<sub>2</sub>SO<sub>4</sub> being a strong acid. In contrast, in the second reaction, appreciable quantities of both HSO<sub>4</sub><sup>−</sup> and SO<sub>4</sub><sup>2−</sup> are present at equilibrium.

````````````{important} Note the Pattern

For a polyprotic acid, acid strength decreases and the p*K*<sub>a</sub> increases with the sequential loss of each proton.

````````````

The hydrogen sulfate ion (HSO<sub>4</sub><sup>−</sup>) is both the conjugate base of H<sub>2</sub>SO<sub>4</sub> and the conjugate acid of SO<sub>4</sub><sup>2−</sup>. Just like water, HSO<sub>4</sub><sup>−</sup> can therefore act as *either* an acid or a base, depending on whether the other reactant is a stronger acid or a stronger base. Conversely, the sulfate ion (SO<sub>4</sub><sup>2−</sup>) is a *polyprotic base* that is capable of accepting two protons in a stepwise manner:

(src-averill-1-0-ch16-s02-s04-eq02)=

Figure 16.6

![Chemical equilibrium: SO₄²⁻(aq) + H₂O(l) ⇌ HSO₄⁻(aq) + OH⁻(aq). The longer arrow points left, toward the reactants.](/images/replacements/fig-16-06-sulfate-water.svg)

*Diagram credit:* original diagram for this edition ([CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/)).

 

(src-averill-1-0-ch16-s02-s04-eq03)=

Figure 16.7

![Chemical equilibrium: HSO₄⁻(aq) + H₂O(l) ⇌ H₂SO₄(aq) + OH⁻(aq). The longer arrow points left, toward the reactants.](/images/replacements/fig-16-07-hydrogen-sulfate-water.svg)

*Diagram credit:* original diagram for this edition ([CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/)).

 

Like any other conjugate acid--base pair, the strengths of the conjugate acids and bases are related by p*K*<sub>a</sub> + p*K*<sub>b</sub> = p*K*<sub>w</sub>. Consider, for example, the HSO<sub>4</sub><sup>−</sup>/ SO<sub>4</sub><sup>2−</sup> conjugate acid--base pair. From [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01), we see that the p*K*<sub>a</sub> of HSO<sub>4</sub><sup>−</sup> is 1.99. Hence the p*K*<sub>b</sub> of SO<sub>4</sub><sup>2−</sup> is 14.00 − 1.99 = 12.01. Thus sulfate is a rather weak base, whereas OH<sup>−</sup> is a strong base, so the equilibrium shown in [Figure 16.6](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s04-eq02) lies to the left. The HSO<sub>4</sub><sup>−</sup> ion is also a very weak base \[p*K*<sub>a</sub> of H<sub>2</sub>SO<sub>4</sub> = 2.0, p*K*<sub>b</sub> of HSO<sub>4</sub><sup>−</sup> = 14 − (−2.0) = 16\], which is consistent with what we expect for the conjugate base of a strong acid. Thus the equilibrium shown in [Figure 16.7](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s04-eq03) also lies almost completely to the left. Once again, equilibrium favors the formation of the weaker acid--base pair.

### Example 3

Predict whether the equilibrium for each reaction lies to the left or the right as written.

1.  $\left. \text{NH}_{4}{}^{+}\text{(aq)} + \text{PO}_{4}{}^{3 -}\text{(aq)}\rightleftharpoons\text{NH}_{3}\text{(aq)} + \text{HPO}_{4}{}^{2 -}\text{(aq)} \right.$
2.  $\left. \text{CH}_{3}\text{CH}_{2}\text{CO}_{2}\text{H(aq)} + \text{CN}^{-}\text{(aq)}\rightleftharpoons\text{CH}_{3}\text{CH}_{2}\text{CO}_{2}{}^{-}\text{(aq)} + \text{HCN(aq)} \right.$

**Given:** balanced chemical equation

**Asked for:** equilibrium position

**Strategy:**

Identify the conjugate acid--base pairs in each reaction. Then refer to [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01), [Table 16.3 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t02), and [Figure 16.2 \"The Relative Strengths of Some Common Conjugate Acid--Base Pairs\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s01-f01) to determine which is the stronger acid and base. Equilibrium always favors the formation of the weaker acid--base pair.

**Solution:**

1.  The conjugate acid--base pairs are NH<sub>4</sub><sup>+</sup>/NH<sub>3</sub> and HPO<sub>4</sub><sup>2−</sup>/PO<sub>4</sub><sup>3−</sup>. According to [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01) and [Table 16.3 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t02), NH<sub>4</sub><sup>+</sup> is a stronger acid (p*K*<sub>a</sub> = 9.25) than HPO<sub>4</sub><sup>2−</sup> (p*K*<sub>a</sub> = 12.32), and PO<sub>4</sub><sup>3−</sup> is a stronger base (p*K*<sub>b</sub> = 1.68) than NH<sub>3</sub> (p*K*<sub>b</sub> = 4.75). The equilibrium will therefore lie to the right, favoring the formation of the weaker acid--base pair:

    ![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/e10ca2d1c7852ba9f6ff27b50994ddb2.avif)

     

2.  The conjugate acid--base pairs are CH<sub>3</sub>CH<sub>2</sub>CO<sub>2</sub>H/CH<sub>3</sub>CH<sub>2</sub>CO<sub>2</sub><sup>−</sup> and HCN/CN<sup>−</sup>. According to [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01), HCN is a weak acid (p*K*<sub>a</sub> = 9.21) and CN<sup>−</sup> is a moderately weak base (p*K*<sub>b</sub> = 4.79). Propionic acid (CH<sub>3</sub>CH<sub>2</sub>CO<sub>2</sub>H) is not listed in [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01), however. In a situation like this, the best approach is to look for a similar compound whose acid--base properties *are* listed. For example, propionic acid and acetic acid are identical except for the groups attached to the carbon atom of the carboxylic acid (−CH<sub>2</sub>CH<sub>3</sub> versus −CH<sub>3</sub>), so we might expect the two compounds to have similar acid--base properties. In particular, we would expect the p*K*<sub>a</sub> of propionic acid to be similar in magnitude to the p*K*<sub>a</sub> of acetic acid. (In fact, the p*K*<sub>a</sub> of propionic acid is 4.87, compared to 4.76 for acetic acid, which makes propionic acid a slightly weaker acid than acetic acid.) Thus propionic acid should be a significantly stronger acid than HCN. Because the stronger acid forms the weaker conjugate base, we predict that cyanide will be a stronger base than propionate. The equilibrium will therefore lie to the right, favoring the formation of the weaker acid--base pair:

    ![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/adadbce193f4b702f22c2f57f7788950.avif)

Exercise

Predict whether the equilibrium for each reaction lies to the left or the right as written.

1.  $\left. \text{H}_{2}\text{O(l)} + \text{HS}^{-}\text{(aq)}\rightleftharpoons\text{OH}^{-}\text{(aq)} + \text{H}_{2}\text{S(aq)} \right.$
2.  $\left. \text{HCO}_{2}{}^{-}\text{(aq)} + \text{HSO}_{4}{}^{-}\text{(aq)}\rightleftharpoons\text{HCO}_{2}\text{H(aq)} + \text{SO}_{4}{}^{2 -}\text{(aq)} \right.$

**Answer:**

1.  left
2.  left

### Acid--Base Properties of Solutions of Salts

We can also use the relative strengths of conjugate acid--base pairs to understand the acid--base properties of solutions of salts. In [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04), you learned that a *neutralization reaction* can be defined as the reaction of an acid and a base to produce a salt and water. That is, another cation, such as Na<sup>+</sup>, replaces the proton on the acid. An example is the reaction of CH<sub>3</sub>CO<sub>2</sub>H, a weak acid, with NaOH, a strong base:

Equation 16.35

$$\underset{\text{acid}}{\text{CH}_{\text{3}}\text{CO}_{\text{2}}\text{H(l)~}} + \underset{\text{base}}{\text{NaOH(s)}}\overset{\text{H}_{2}\text{O}}{\rightarrow}\underset{\text{salt}}{\text{CH}_{3}\text{CO}_{2}\text{Na(aq)~}} + \underset{\text{water}}{\text{H}_{2}\text{O(l)}}$$

Depending on the acid--base properties of its component ions, however, a salt can dissolve in water to produce a neutral solution, a basic solution, or an acidic solution.

When a salt such as NaCl dissolves in water, it produces Na<sup>+</sup>(aq) and Cl<sup>−</sup>(aq) ions. Using a Lewis approach, the Na<sup>+</sup> ion can be viewed as an acid because it is an electron pair acceptor, although its low charge and relatively large radius make it a very weak acid. The Cl<sup>−</sup> ion is the conjugate base of the strong acid HCl, so it has essentially no basic character. Consequently, dissolving NaCl in water has no effect on the pH of a solution, and the solution remains neutral.

Now let\'s compare this behavior to the behavior of aqueous solutions of potassium cyanide and sodium acetate. Again, the cations (K<sup>+</sup> and Na<sup>+</sup>) have essentially no acidic character, but the anions (CN<sup>−</sup> and CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>) are weak bases that can react with water because they are the conjugate bases of the weak acids HCN and acetic acid, respectively.

Figure 16.8

![Chemical equilibrium: CN⁻(aq) + H₂O(l) ⇌ HCN(aq) + OH⁻(aq), with the longer arrow pointing left.](/images/section_20/3915c7352e2c61241a7dfd8ef207a08c.avif)

 

(src-averill-1-0-ch16-s02-s05-eq03)=

Figure 16.9

![Chemical equilibrium: CH₃CO₂⁻(aq) + H₂O(l) ⇌ CH₃CO₂H(aq) + OH⁻(aq), with the longer arrow pointing left.](/images/section_20/32e234e7e5427cf3447063e5de4989dc.avif)

 

Neither reaction proceeds very far to the right as written because the formation of the weaker acid--base pair is favored. Both HCN and acetic acid are stronger acids than water, and hydroxide is a stronger base than either acetate or cyanide, so in both cases, the equilibrium lies to the left. Nonetheless, each of these reactions generates enough hydroxide ions to produce a basic solution. For example, the pH of a 0.1 M solution of sodium acetate or potassium cyanide at 25°C is 8.8 or 11.1, respectively. From [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01) and [Figure 16.2 \"The Relative Strengths of Some Common Conjugate Acid--Base Pairs\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s01-f01), we can see that CN<sup>−</sup> is a stronger base (p*K*<sub>b</sub> = 4.79) than acetate (p*K*<sub>b</sub> = 9.24), which is consistent with KCN producing a more basic solution than sodium acetate at the same concentration.

In contrast, the conjugate acid of a weak base should be a weak acid ([Figure 16.2 \"The Relative Strengths of Some Common Conjugate Acid--Base Pairs\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s01-f01)). For example, ammonium chloride and pyridinium chloride are salts produced by reacting ammonia and pyridine, respectively, with HCl. As you already know, the chloride ion is such a weak base that it does not react with water. In contrast, the cations of the two salts are weak acids that react with water as follows:

(src-averill-1-0-ch16-s02-s05-eq04)=

Figure 16.10

![Chemical equilibrium: NH₄⁺(aq) + H₂O(l) ⇌ NH₃(aq) + H₃O⁺(aq), with the longer arrow pointing left.](/images/section_20/4a509d4d27b946cd643fc195142fbc2e.avif)

 

Figure 16.11

![Chemical equilibrium: C₅H₅NH⁺(aq) + H₂O(l) ⇌ C₅H₅N(aq) + H₃O⁺(aq), with the longer arrow pointing left.](/images/section_20/533c2455e62e5e3ea775f43b4d0b2eeb.avif)

 

[Figure 16.2 \"The Relative Strengths of Some Common Conjugate Acid--Base Pairs\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s01-f01) shows that H<sub>3</sub>O<sup>+</sup> is a stronger acid than either NH<sub>4</sub><sup>+</sup> or C<sub>5</sub>H<sub>5</sub>NH<sup>+</sup>, and conversely, ammonia and pyridine are both stronger bases than water. The equilibrium will therefore lie far to the left in both cases, favoring the weaker acid--base pair. The H<sub>3</sub>O<sup>+</sup> concentration produced by the reactions is great enough, however, to decrease the pH of the solution significantly: the pH of a 0.10 M solution of ammonium chloride or pyridinium chloride at 25°C is 5.13 or 3.12, respectively. This is consistent with the information shown in [Figure 16.2 \"The Relative Strengths of Some Common Conjugate Acid--Base Pairs\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s01-f01), indicating that the pyridinium ion is more acidic than the ammonium ion.

What happens with aqueous solutions of a salt such as ammonium acetate, where both the cation *and* the anion can react separately with water to produce an acid and a base, respectively? According to [Figure 16.10](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s05-eq04), the ammonium ion will lower the pH, while according to [Figure 16.9](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s05-eq03), the acetate ion will raise the pH. This particular case is unusual, in that the cation is as strong an acid as the anion is a base (p*K*<sub>a</sub> ≈ p*K*<sub>b</sub>). Consequently, the two effects cancel, and the solution remains neutral. With salts in which the cation is a stronger acid than the anion is a base, the final solution has a pH \< 7.00. Conversely, if the cation is a weaker acid than the anion is a base, the final solution has a pH \> 7.00.

Solutions of simple salts of metal ions can also be acidic, even though a metal ion cannot donate a proton directly to water to produce H<sub>3</sub>O<sup>+</sup>. Instead, a metal ion can act as a Lewis acid and interact with water, a Lewis base, by coordinating to a lone pair of electrons on the oxygen atom to form a hydrated metal ion (part (a) in [Figure 16.12 \"Effect of a Metal Ion on the Acidity of Water\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s05-f01)), as discussed in [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04). A water molecule coordinated to a metal ion is more acidic than a free water molecule for two reasons. First, repulsive electrostatic interactions between the positively charged metal ion and the partially positively charged hydrogen atoms of the coordinated water molecule make it easier for the coordinated water to lose a proton.

![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/b6d354f5baefcb11543469e06c0a47ff.avif)

Second, the positive charge on the Al<sup>3+</sup> ion attracts electron density from the oxygen atoms of the water molecules, which decreases the electron density in the O--H bonds, as shown in part (b) in [Figure 16.12 \"Effect of a Metal Ion on the Acidity of Water\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s05-f01). With less electron density between the O atoms and the H atoms, the O--H bonds are weaker than in a free H<sub>2</sub>O molecule, making it easier to lose a H<sup>+</sup> ion.

(src-averill-1-0-ch16-s02-s05-f01)=

Figure 16.12 Effect of a Metal Ion on the Acidity of Water

![Figure 16.12 Effect of a Metal Ion on the Acidity of Water](/images/section_20/cd0e612043ae85f5c1b619e49c829be9.avif)

\(a\) Reaction of the metal ion Al<sup>3+</sup> with water to form the hydrated metal ion is an example of a Lewis acid--base reaction. (b) The positive charge on the aluminum ion attracts electron density from the oxygen atoms, which shifts electron density away from the O--H bonds. The decrease in electron density weakens the O--H bonds in the water molecules and makes it easier for them to lose a proton.

The magnitude of this effect depends on the following two factors ([Figure 16.13 \"The Effect of the Charge and Radius of a Metal Ion on the Acidity of a Coordinated Water Molecule\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s05-f02)):

1.  **The** *charge* **on the metal ion.** A divalent ion (M<sup>2+</sup>) has approximately twice as strong an effect on the electron density in a coordinated water molecule as a monovalent ion (M<sup>+</sup>) of the same radius.
2.  **The** *radius* **of the metal ion.** For metal ions with the same charge, the smaller the ion, the shorter the internuclear distance to the oxygen atom of the water molecule and the greater the effect of the metal on the electron density distribution in the water molecule.

(src-averill-1-0-ch16-s02-s05-f02)=

Figure 16.13 The Effect of the Charge and Radius of a Metal Ion on the Acidity of a Coordinated Water Molecule

![Figure 16.13 The Effect of the Charge and Radius of a Metal Ion on the Acidity of a Coordinated Water Molecule](/images/section_20/ccc1cbbe597dfda4813d5854f16e76b8.avif)

The contours show the electron density on the O atoms and the H atoms in both a free water molecule (left) and water molecules coordinated to Na<sup>+</sup>, Mg<sup>2+</sup>, and Al<sup>3+</sup> ions. These contour maps demonstrate that the smallest, most highly charged metal ion (Al<sup>3+</sup>) causes the greatest decrease in electron density of the O--H bonds of the water molecule. Due to this effect, the acidity of hydrated metal ions increases as the charge on the metal ion increases and its radius decreases.

Thus aqueous solutions of small, highly charged metal ions, such as Al<sup>3+</sup> and Fe<sup>3+</sup>, are acidic:

Equation 16.36

$$\left. {\lbrack\text{Al}{(\text{H}_{2}\text{O})}_{6}\rbrack}^{3 +}\left( \text{aq} \right)\rightleftharpoons{\lbrack\text{Al}{(\text{H}_{2}\text{O})}_{5}\text{(OH)}\rbrack}^{2 +}\text{(aq)} + \text{H}^{+}\text{(aq)} \right.$$

The \[Al(H<sub>2</sub>O)<sub>6</sub>\]<sup>3+</sup> ion has a p*K*<sub>a</sub> of 5.0, making it almost as strong an acid as acetic acid. Because of the two factors described previously, the most important parameter for predicting the effect of a metal ion on the acidity of coordinated water molecules is the *charge-to-radius ratio* of the metal ion. A number of pairs of metal ions that lie on a diagonal line in the periodic table, such as Li<sup>+</sup> and Mg<sup>2+</sup> or Ca<sup>2+</sup> and Y<sup>3+</sup>, have different sizes and charges but similar charge-to-radius ratios. As a result, these pairs of metal ions have similar effects on the acidity of coordinated water molecules, and they often exhibit other significant similarities in chemistry as well.

````````````{important} Note the Pattern

Solutions of small, highly charged metal ions in water are acidic.

````````````

Reactions such as those discussed in this section, in which a salt reacts with water to give an acidic or basic solution, are often called hydrolysis reactions[^chem-9]. Using a separate name for this type of reaction is unfortunate because it suggests that they are somehow different. In fact, hydrolysis reactions are just acid--base reactions in which the acid is a cation or the base is an anion; they obey the same principles and rules as all other acid--base reactions.

````````````{important} Note the Pattern

A hydrolysis reaction is an acid--base reaction.

````````````

### Example 4

Predict whether aqueous solutions of these compounds are acidic, basic, or neutral.

1.  KNO<sub>3</sub>
2.  CrBr<sub>3</sub>·6H<sub>2</sub>O
3.  Na<sub>2</sub>SO<sub>4</sub>

**Given:** compound

**Asked for:** acidity or basicity of aqueous solution

**Strategy:**

**A** Assess the acid--base properties of the cation and the anion. If the cation is a weak Lewis acid, it will not affect the pH of the solution. If the cation is the conjugate acid of a weak base or a relatively highly charged metal cation, however, it will react with water to produce an acidic solution.

**B** If the anion is the conjugate base of a strong acid, it will not affect the pH of the solution. If, however, the anion is the conjugate base of a weak acid, the solution will be basic.

**Solution:**

1.  **A** The K<sup>+</sup> cation has a small positive charge (+1) and a relatively large radius (because it is in the fourth row of the periodic table), so it is a very weak Lewis acid.

    **B** The NO<sub>3</sub><sup>−</sup> anion is the conjugate base of a strong acid, so it has essentially no basic character ([Table 16.1 \"Definitions of Acids and Bases\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s01-t01)). Hence neither the cation nor the anion will react with water to produce H<sup>+</sup> or OH<sup>−</sup>, and the solution will be neutral.

2.  **A** The Cr<sup>3+</sup> ion is a relatively highly charged metal cation that should behave similarly to the Al<sup>3+</sup> ion and form the \[Cr(H<sub>2</sub>O)<sub>6</sub>\]<sup>3+</sup> complex, which will behave as a weak acid:

    ![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/5c666c1597c1833dc689a6022dd8a9bb.avif)

     

    **B** The Br<sup>−</sup> anion is a very weak base (it is the conjugate base of the strong acid HBr), so it does not affect the pH of the solution. Hence the solution will be acidic.

3.  **A** The Na<sup>+</sup> ion, like the K<sup>+</sup>, is a very weak acid, so it should not affect the acidity of the solution.

    **B** In contrast, SO<sub>4</sub><sup>2−</sup> is the conjugate base of HSO<sub>4</sub><sup>−</sup>, which is a weak acid. Hence the SO<sub>4</sub><sup>2−</sup> ion will react with water as shown in [Figure 16.6](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s04-eq02) to give a slightly basic solution.

Exercise

Predict whether aqueous solutions of the following are acidic, basic, or neutral.

1.  KI
2.  Mg(ClO<sub>4</sub>)<sub>2</sub>
3.  NaHS

**Answer:**

1.  neutral
2.  acidic
3.  basic (due to the reaction of HS<sup>−</sup> with water to form H<sub>2</sub>S and OH<sup>−</sup>)

````````````{important} Summary

Two species that differ by only a proton constitute a **conjugate acid--base pair**. The magnitude of the equilibrium constant for an ionization reaction can be used to determine the relative strengths of acids and bases. For an aqueous solution of a weak acid, the dissociation constant is called the **acid ionization constant (***K*<sub>**a**</sub>**)**. Similarly, the equilibrium constant for the reaction of a weak base with water is the **base ionization constant (***K*<sub>**b**</sub>**)**. For any conjugate acid--base pair, *K*<sub>a</sub>*K*<sub>b</sub> = *K*<sub>w</sub>. Smaller values of p*K*<sub>a</sub> correspond to larger acid ionization constants and hence stronger acids. Conversely, smaller values of p*K*<sub>b</sub> correspond to larger base ionization constants and hence stronger bases. At 25°C, p*K*<sub>a</sub> + p*K*<sub>b</sub> = 14.00. Acid--base reactions always proceed in the direction that produces the weaker acid--base pair. No acid stronger than H<sub>3</sub>O<sup>+</sup> and no base stronger than OH<sup>−</sup> can exist in aqueous solution, leading to the phenomenon known as the **leveling effect**. Polyprotic acids (and bases) lose (and gain) protons in a stepwise manner, with the fully protonated species being the strongest acid and the fully deprotonated species the strongest base. A salt can dissolve in water to produce a neutral, a basic, or an acidic solution, depending on whether it contains the conjugate base of a weak acid as the anion (A<sup>−</sup>), the conjugate acid of a weak base as the cation (BH<sup>+</sup>), or both. Salts that contain small, highly charged metal ions produce acidic solutions in water. The reaction of a salt with water to produce an acidic or a basic solution is called a **hydrolysis reaction**.

````````````

````````````{important} Key Takeaways

- Acid--base reactions always contain two conjugate acid--base pairs.
- Each acid and each base has an associated ionization constant that corresponds to its acid or base strength.

````````````

````````````{important} Key Equations

**Acid ionization constant**

[Equation 16.16](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq03): $K_{\text{a}} = \frac{\lbrack\text{H}_{3}\text{O}^{+}\rbrack\lbrack\text{A}^{-}\rbrack}{\text{[HA]}}$

**Base ionization constant**

[Equation 16.18](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq05): $K_{\text{b}} = \frac{\lbrack\text{BH}^{+}\rbrack\lbrack\text{OH}^{-}\rbrack}{\text{[B]}}$

**Relationship between** *K* **<sub>a</sub> and** *K* **<sub>b</sub> of a conjugate acid--base pair**

[Equation 16.23](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq10): *K*<sub>a</sub>*K*<sub>b</sub> = *K*<sub>w</sub>

**Definition of p** *K* **<sub>a</sub>**

[Equation 16.24](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq11): p*K*<sub>a</sub> = −log<sub>10</sub>*K*<sub>a</sub>

[Equation 16.25](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq12): $K_{\text{a}} = \text{1}0^{- \text{p}K_{\text{a}}}$

**Definition of p** *K* **<sub>b</sub>**

[Equation 16.26](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq13): p*K*<sub>a</sub> = −log<sub>10</sub>*K*<sub>a</sub>

[Equation 16.27](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq14): $K_{\text{b}} = 10^{- \text{p}K_{\text{b}}}$

**Relationship between p** *K* **<sub>a</sub> and p** *K* **<sub>b</sub> of a conjugate acid--base pair**

[Equation 16.28](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq15): p*K*<sub>a</sub> + p*K*<sub>b</sub> = p*K*<sub>w</sub>

[Equation 16.29](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq16): p*K*<sub>a</sub> + p*K*<sub>b</sub> = 14.00 (at 25°C)

````````````

### Conceptual Problems

1.  Identify the conjugate acid--base pairs in each equilibrium.

    1.  $\left. \text{HSO}_{4}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{SO}_{4}{}^{2 -}\text{(aq)} + \text{H}_{3}\text{O}^{+}\text{(aq)} \right.$
    2.  $\left. \text{C}_{3}\text{H}_{7}\text{NO}_{2}\text{(aq)} + \text{H}_{3}\text{O}^{+}\text{(aq)}\rightleftharpoons\text{C}_{3}\text{H}_{8}\text{NO}_{2}{}^{+}\text{(aq)} + \text{H}_{2}\text{O(l)} \right.$
    3.  $\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)} + \text{NH}_{3}\text{(aq)}\rightleftharpoons\text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} + \text{NH}_{4}{}^{+}\text{(aq)} \right.$
    4.  $\left. \text{SbF}_{5}\text{(aq)} + 2\text{HF(aq)}\rightleftharpoons\text{H}_{2}\text{F}^{+}\text{(aq)} + \text{SbF}_{6}{}^{-}\text{(aq)} \right.$

2.  Identify the conjugate acid--base pairs in each equilibrium.

    1.  $\left. \text{HF(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{H}_{3}\text{O}^{+}\text{(aq)} + \text{F}^{-}\text{(aq)} \right.$
    2.  $\left. \text{CH}_{3}\text{CH}_{2}\text{NH}_{2}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{CH}_{3}\text{CH}_{2}\text{NH}_{3}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
    3.  $\left. \text{C}_{3}\text{H}_{7}\text{NO}_{2}\text{(aq)} + \text{OH}^{-}\text{(aq)}\rightleftharpoons\text{C}_{3}\text{H}_{6}\text{NO}_{2}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)} \right.$
    4.  $\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)} + 2\text{HF(aq)}\rightleftharpoons\text{CH}_{3}\text{C(OH)}_{2}{}^{+}\text{(aq)} + \text{HF}_{2}{}^{-}\text{(aq)} \right.$

3.  Salts such as NaH contain the hydride ion (H<sup>−</sup>). When sodium hydride is added to water, it produces hydrogen gas in a highly vigorous reaction. Write a balanced chemical equation for this reaction and identify the conjugate acid--base pairs.

4.  Write the expression for *K*<sub>a</sub> for each reaction.

    1.  $\left. \text{HCO}_{3}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{CO}_{3}{}^{2 -}\text{(aq)} + \text{H}_{3}\text{O}^{+}\text{(aq)} \right.$
    2.  $\left. \text{formic~acid(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{formate(aq)} + \text{H}_{3}\text{O}^{+}\text{(aq)} \right.$
    3.  $\left. \text{H}_{3}\text{PO}_{4}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{H}_{2}\text{PO}_{4}{}^{-}\text{(aq)} + \text{H}_{3}\text{O}^{+}\text{(aq)} \right.$

5.  Write an expression for the ionization constant *K*<sub>b</sub> for each reaction.

    1.  $\left. \text{OCH}_{3}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{HOCH}_{3}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
    2.  $\left. \text{NH}_{2}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{NH}_{3}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
    3.  $\left. \text{S}^{2 -}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{HS}^{-}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$

6.  Predict whether each equilibrium lies primarily to the left or to the right.

    1.  $\left. \text{HBr(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{H}_{3}\text{O}^{+}\text{(aq)} + \text{Br}^{-}\text{(aq)} \right.$
    2.  $\left. \text{NaH(soln)} + \text{NH}_{3}\text{(l)}\rightleftharpoons\text{H}_{2}\text{(soln)} + \text{NaNH}_{2}\text{(soln)} \right.$
    3.  $\left. \text{OCH}_{3}{}^{-}\text{(aq)} + \text{NH}_{3}\text{(aq)}\rightleftharpoons\text{CH}_{3}\text{OH(aq)} + \text{NH}_{2}{}^{-}\text{(aq)} \right.$
    4.  $\left. \text{NH}_{3}\text{(aq)} + \text{HCl(aq)}\rightleftharpoons\text{NH}_{4}{}^{+}\text{(aq)} + \text{Cl}^{-}\text{(aq)} \right.$

7.  Species that are strong bases in water, such as CH<sub>3</sub><sup>−</sup>, NH<sub>2</sub><sup>−</sup>, and S<sup>2−</sup>, are leveled to the strength of OH<sup>−</sup>, the conjugate base of H<sub>2</sub>O. Because their relative base strengths are indistinguishable in water, suggest a method for identifying which is the strongest base. How would you distinguish between the strength of the acids HIO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>, and HClO<sub>4</sub>?

8.  Is it accurate to say that a 2.0 M solution of H<sub>2</sub>SO<sub>4</sub>, which contains two acidic protons per molecule, is 4.0 M in H<sup>+</sup>? Explain your answer.

9.  The alkalinity of soil is defined by the following equation: alkalinity = \[HCO<sub>3</sub><sup>−</sup>\] + 2\[CO<sub>3</sub><sup>2−</sup>\] + \[OH<sup>−</sup>\] − \[H<sup>+</sup>\]. The source of both HCO<sub>3</sub><sup>−</sup> and CO<sub>3</sub><sup>2−</sup> is H<sub>2</sub>CO<sub>3</sub>. Explain why the basicity of soil is defined in this way.

10. Why are aqueous solutions of salts such as CaCl<sub>2</sub> neutral? Why is an aqueous solution of NaNH<sub>2</sub> basic?

11. Predict whether aqueous solutions of the following are acidic, basic, or neutral.

    1.  Li<sub>3</sub>N
    2.  NaH
    3.  KBr
    4.  C<sub>2</sub>H<sub>5</sub>NH<sub>3</sub><sup>+</sup>Cl<sup>−</sup>

12. When each compound is added to water, would you expect the pH of the solution to increase, decrease, or remain the same?

    1.  LiCH<sub>3</sub>
    2.  MgCl<sub>2</sub>
    3.  K<sub>2</sub>O
    4.  (CH<sub>3</sub>)<sub>2</sub>NH<sub>2</sub><sup>+</sup>Br<sup>−</sup>

13. Which complex ion would you expect to be more acidic---Pb(H<sub>2</sub>O)<sub>4</sub><sup>2+</sup> or Sn(H<sub>2</sub>O)<sub>4</sub><sup>2+</sup>? Why?

14. Would you expect Sn(H<sub>2</sub>O)<sub>4</sub><sup>2+</sup> or Sn(H<sub>2</sub>O)<sub>6</sub><sup>4+</sup> to be more acidic? Why?

15. Is it possible to arrange the hydrides LiH, RbH, KH, CsH, and NaH in order of increasing base strength in aqueous solution? Why or why not?

### Answer

1.  1.  $\left. \overset{\text{acid~}1}{\text{HSO}_{4}{}^{-}\text{(aq)~}} + \underset{\text{base~}2}{\text{H}_{2}\text{O(l)}}\rightleftharpoons\overset{\text{base~}1}{\text{SO}_{4}{}^{2 -}\text{(aq)}}\text{~+~}\underset{\text{acid~}2}{\text{H}_{3}\text{O}^{+}\text{(aq)}} \right.$
    2.  $\left. \underset{\text{base~}2}{\text{C}_{3}\text{H}_{7}\text{NO}_{2}\text{(aq)}}\text{~+~}\overset{\text{acid~}1}{\text{H}_{3}\text{O}^{+}\text{(aq)}}\rightleftharpoons\underset{\text{acid~}2}{\text{C}_{3}\text{H}_{8}\text{NO}_{2}{}^{+}\text{(aq)}}\text{~+~}\overset{\text{base~}1}{\text{H}_{2}\text{O(l)}} \right.$
    3.  $\left. \overset{\text{acid~}1}{\text{HOAc(aq)}}\text{~+~}\underset{\text{base~}2}{\text{NH}_{3}\text{(aq)}}\rightleftharpoons\overset{\text{base~}1}{\text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)}}\text{~+~}\underset{\text{acid~}2}{\text{NH}_{4}{}^{+}\text{(aq)}} \right.$
    4.  $\left. \overset{\text{acid~}1}{\text{SbF}_{5}\text{(aq)}}\text{~+~}\underset{\text{base~}2}{2\text{HF(aq)}}\rightleftharpoons\underset{\text{acid~}2}{\text{H}_{2}\text{F}^{+}\text{(aq)}}\text{~+~}\overset{\text{base~}1}{\text{SbF}_{6}{}^{-}\text{(aq)}} \right.$
2.  
3.  
4.  
5.  
6.  
7.  
8.  
9.  
10. 
11. 
12. 
13. 
14. 
15. 

### Numerical Problems

1.  Arrange these acids in order of increasing strength.

    - acid A: p*K*<sub>a</sub> = 1.52
    - acid B: p*K*<sub>a</sub> = 6.93
    - acid C: p*K*<sub>a</sub> = 3.86

    Given solutions with the same initial concentration of each acid, which would have the highest percent ionization?

2.  Arrange these bases in order of increasing strength:

    - base A: p*K*<sub>b</sub> = 13.10
    - base B: p*K*<sub>b</sub> = 8.74
    - base C: p*K*<sub>b</sub> = 11.87

    Given solutions with the same initial concentration of each base, which would have the highest percent ionization?

3.  Calculate the *K*<sub>a</sub> and the p*K*<sub>a</sub> of the conjugate acid of a base with each p*K*<sub>b</sub> value.

    1.  3.80
    2.  7.90
    3.  13.70
    4.  1.40
    5.  −2.50

4.  Benzoic acid is a food preservative with a p*K*<sub>a</sub> of 4.20. Determine the *K*<sub>b</sub> and the p*K*<sub>b</sub> for the benzoate ion.

5.  Determine *K*<sub>a</sub> and p*K*<sub>a</sub> of boric acid \[B(OH)<sub>3</sub>\], solutions of which are occasionally used as an eyewash; the p*K*<sub>b</sub> of its conjugate base is 4.80.

### Answers

1.  acid B \< acid C \< acid A (strongest)

2.  

3.  1.  *K*<sub>a</sub> = 6.3 × 10<sup>−11</sup>; p*K*<sub>a</sub> = 10.20
    2.  *K*<sub>a</sub> = 7.9 × 10<sup>−7</sup>; p*K*<sub>a</sub> = 6.10
    3.  *K*<sub>a</sub> = 0.50; p*K*<sub>a</sub> = 0.30
    4.  *K*<sub>a</sub> = 2.5 × 10<sup>−13</sup>; p*K*<sub>a</sub> = 12.60
    5.  *K*<sub>a</sub> = 3.2 × 10<sup>−17</sup>; p*K*<sub>a</sub> = 16.50

4.  

5.  *K*<sub>a</sub> = 6.3 × 10<sup>−10</sup> p*K*<sub>a</sub> = 9.20

(src-averill-1-0-ch16-s03)=

## 16.3 Molecular Structure and Acid--Base Strength

````````````{note} Learning Objective

1.  To understand how molecular structure affects the strength of an acid or base.

````````````

We have seen that the strengths of acids and bases vary over many orders of magnitude. In this section, we explore some of the structural and electronic factors that control the acidity or basicity of a molecule.

### Bond Strengths

In general, the stronger the A--H or B--H<sup>+</sup> bond, the less likely the bond is to break to form H<sup>+</sup> ions and thus the less acidic the substance. This effect can be illustrated using the hydrogen halides:

````````{list-table}
:header-rows: 1

- - Relative Acid Strength
  - HF
  - \<
  - HCl
  - \<
  - HBr
  - \<
  - HI
- - H--X Bond Energy (kJ/mol)
  - 570
  -  
  - 432
  -  
  - 366
  -  
  - 298
- - p*K*<sub>a</sub>
  - 3.20
  -  
  - −6.1
  -  
  - −8.9
  -  
  - −9.3

````````

The trend in bond energies is due to a steady decrease in overlap between the 1*s* orbital of hydrogen and the valence orbital of the halogen atom as the size of the halogen increases. The larger the atom to which H is bonded, the weaker the bond. Thus the bond between H and a large atom in a given family, such as I or Te, is weaker than the bond between H and a smaller atom in the same family, such as F or O. As a result, *acid strengths of binary hydrides increase as we go down a column of the periodic table*. For example, the order of acidity for the binary hydrides of Group 16 is as follows, with p*K*<sub>a</sub> values in parentheses: H<sub>2</sub>O (14.00 = p*K*<sub>w</sub>) \< H<sub>2</sub>S (7.05) \< H<sub>2</sub>Se (3.89) \< H<sub>2</sub>Te (2.6).

### Stability of the Conjugate Base

Whether we write an acid--base reaction as $\left. \text{AH}\rightleftharpoons\text{A}^{-} + \text{H}^{+} \right.$ or as $\left. \text{BH}^{+}\rightleftharpoons\text{B} + \text{H}^{+}\text{,} \right.$ the conjugate base (A<sup>−</sup> or B) contains one more lone pair of electrons than the parent acid (AH or BH<sup>+</sup>). *Any factor that stabilizes the lone pair on the conjugate base favors dissociation of H+ and makes the parent acid a stronger acid.* Let's see how this explains the relative acidity of the binary hydrides of the elements in the second row of the periodic table. The observed order of increasing acidity is the following, with p*K*<sub>a</sub> values in parentheses: CH<sub>4</sub> (~50) \<\< NH<sub>3</sub> (~36) \< H<sub>2</sub>O (14.00) \< HF (3.20). Consider, for example, the compounds at both ends of this series: methane and hydrogen fluoride. The conjugate base of CH<sub>4</sub> is CH<sub>3</sub><sup>−</sup>, and the conjugate base of HF is F<sup>−</sup>. Because fluorine is much more electronegative than carbon, fluorine can better stabilize the negative charge in the F<sup>−</sup> ion than carbon can stabilize the negative charge in the CH<sub>3</sub><sup>−</sup> ion. Consequently, HF has a greater tendency to dissociate to form H<sup>+</sup> and F<sup>−</sup> than does methane to form H<sup>+</sup> and CH<sub>3</sub><sup>−</sup>, making HF a much stronger acid than CH<sub>4</sub>.

The same trend is predicted by analyzing the properties of the conjugate acids. For a series of compounds of the general formula HE, as the electronegativity of E increases, the E--H bond becomes more polar, favoring dissociation to form E<sup>−</sup> and H<sup>+</sup>. Due to both the increasing stability of the conjugate base and the increasing polarization of the E--H bond in the conjugate acid, *acid strengths of binary hydrides increase as we go from left to right across a row of the periodic table*.

````````````{important} Note the Pattern

Acid strengths of binary hydrides *increase* as we go *down* a column or *from left to right* across a row of the periodic table.

````````````

### Inductive Effects

Atoms or groups of atoms in a molecule other than those to which H is bonded can induce a change in the distribution of electrons within the molecule. This is called an *inductive effect*, and, much like the coordination of water to a metal ion, it can have a major effect on the acidity or basicity of the molecule. For example, the hypohalous acids (general formula HOX, with X representing a halogen) all have a hydrogen atom bonded to an oxygen atom. In aqueous solution, they all produce the following equilibrium:

Equation 16.37

$$\left. \text{HOX(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{OX}^{-}\text{(aq)} \right.$$

The acidities of these acids vary by about three orders of magnitude, however, due to the difference in electronegativity of the halogen atoms:

````````{list-table}
:header-rows: 1

- - HOX
  - Electronegativity of X
  - p*K*<sub>a</sub>
- - HOCl
  - 3.0
  - 7.40
- - HOBr
  - 2.8
  - 8.55
- - HOI
  - 2.5
  - 10.5

````````

As the electronegativity of X increases, the distribution of electron density within the molecule changes: the electrons are drawn more strongly toward the halogen atom and, in turn, away from the H in the O--H bond, thus weakening the O--H bond and allowing dissociation of hydrogen as H<sup>+</sup>.

The acidity of oxoacids, with the general formula HOXO<sub>*n*</sub> (*n* = 0−3), depends strongly on the number of terminal oxygen atoms attached to the central atom X. As shown in [Figure 16.14 \"The Relationship between the Acid Strengths of the Oxoacids of Chlorine and the Electron Density on the O--H Unit\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s03-s03-f01), the *K*<sub>a</sub> values of the oxoacids of chlorine increase by a factor of about 10<sup>4</sup> to 10<sup>6</sup> with each oxygen as successive oxygen atoms are added. The increase in acid strength with increasing number of terminal oxygen atoms is due to both an inductive effect and increased stabilization of the conjugate base.

````````````{important} Note the Pattern

Any inductive effect that withdraws electron density from an O--H bond increases the acidity of the compound.

````````````

Because oxygen is the second most electronegative element, adding terminal oxygen atoms causes electrons to be drawn away from the O--H bond, making it weaker and thereby increasing the strength of the acid. The colors in [Figure 16.14 \"The Relationship between the Acid Strengths of the Oxoacids of Chlorine and the Electron Density on the O--H Unit\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s03-s03-f01) show how the electrostatic potential, a measure of the strength of the interaction of a point charge at any place on the surface of the molecule, changes as the number of terminal oxygen atoms increases. In [Figure 16.14 \"The Relationship between the Acid Strengths of the Oxoacids of Chlorine and the Electron Density on the O--H Unit\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s03-s03-f01) and [Figure 16.15 \"The Relationship between Delocalization of the Negative Charge in the Oxoanions of Chlorine and the Number of Terminal Oxygen Atoms\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s03-s03-f02), blue corresponds to low electron densities, while red corresponds to high electron densities. The oxygen atom in the O--H unit becomes steadily less red from HClO to HClO<sub>4</sub> (also written as HOClO<sub>3</sub>), while the H atom becomes steadily bluer, indicating that the electron density on the O--H unit decreases as the number of terminal oxygen atoms increases. The decrease in electron density in the O--H bond weakens it, making it easier to lose hydrogen as H<sup>+</sup> ions, thereby increasing the strength of the acid.

(src-averill-1-0-ch16-s03-s03-f01)=

Figure 16.14 The Relationship between the Acid Strengths of the Oxoacids of Chlorine and the Electron Density on the O--H Unit

![Figure 16.14 The Relationship between the Acid Strengths of the Oxoacids of Chlorine and the Electron Density on the O--H Unit](/images/section_20/cbfd507c1a19b98db1f5201e5ab728ed.avif)

These electrostatic potential maps show how the electron density on the O--H unit decreases as the number of terminal oxygen atoms increases. Blue corresponds to low electron densities, whereas red corresponds to high electron densities.

Source: Chlorine oxoacids p*K*<sub>a</sub> values from J. R. Bowser, *Inorganic Chemistry* (Pacific Grove, CA: Brooks-Cole,1993).

At least as important, however, is the effect of delocalization of the negative charge in the conjugate base. As shown in [Figure 16.15 \"The Relationship between Delocalization of the Negative Charge in the Oxoanions of Chlorine and the Number of Terminal Oxygen Atoms\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s03-s03-f02), the number of resonance structures that can be written for the oxoanions of chlorine increases as the number of terminal oxygen atoms increases, allowing the single negative charge to be delocalized over successively more oxygen atoms. The electrostatic potential plots in [Figure 16.15 \"The Relationship between Delocalization of the Negative Charge in the Oxoanions of Chlorine and the Number of Terminal Oxygen Atoms\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s03-s03-f02) demonstrate that the electron density on the terminal oxygen atoms decreases steadily as their number increases. The oxygen atom in ClO<sup>−</sup> is red, indicating that it is electron rich, and the color of oxygen progressively changes to green in ClO<sub>4</sub><sup>−</sup>, indicating that the oxygen atoms are becoming steadily less electron rich through the series. For example, in the perchlorate ion (ClO<sub>4</sub><sup>−</sup>), the single negative charge is delocalized over all four oxygen atoms, whereas in the hypochlorite ion (OCl<sup>−</sup>), the negative charge is largely localized on a single oxygen atom ([Figure 16.15 \"The Relationship between Delocalization of the Negative Charge in the Oxoanions of Chlorine and the Number of Terminal Oxygen Atoms\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s03-s03-f02)). As a result, the perchlorate ion has no localized negative charge to which a proton can bind. Consequently, the perchlorate anion has a much lower affinity for a proton than does the hypochlorite ion, and perchloric acid is one of the strongest acids known.

````````````{important} Note the Pattern

Electron delocalization in the conjugate base increases acid strength.

````````````

(src-averill-1-0-ch16-s03-s03-f02)=

Figure 16.15 The Relationship between Delocalization of the Negative Charge in the Oxoanions of Chlorine and the Number of Terminal Oxygen Atoms

![Figure 16.15 The Relationship between Delocalization of the Negative Charge in the Oxoanions of Chlorine and the Number of Terminal Oxygen Atoms](/images/section_20/99db2ab846ba9253de6cfe75d12abf9c.avif)

As the number of terminal oxygen atoms increases, the number of resonance structures that can be written for the oxoanions of chlorine also increases, and the single negative charge is delocalized over more oxygen atoms. As these electrostatic potential plots demonstrate, the electron density on the terminal oxygen atoms decreases steadily as their number increases. As the electron density on the oxygen atoms decreases, so does their affinity for a proton, making the anion less basic. As a result, the parent oxoacid is more acidic.

Similar inductive effects are also responsible for the trend in the acidities of oxoacids that have the same number of oxygen atoms as we go across a row of the periodic table from left to right. For example, H<sub>3</sub>PO<sub>4</sub> is a weak acid, H<sub>2</sub>SO<sub>4</sub> is a strong acid, and HClO<sub>4</sub> is one of the strongest acids known. The number of terminal oxygen atoms increases steadily across the row, consistent with the observed increase in acidity. In addition, the electronegativity of the central atom increases steadily from P to S to Cl, which causes electrons to be drawn from oxygen to the central atom, weakening the O--H bond and increasing the strength of the oxoacid.

Careful inspection of the data in [Table 16.4 \"Values of p\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s03-s03-t01) shows two apparent anomalies: carbonic acid and phosphorous acid. If carbonic acid (H<sub>2</sub>CO<sub>3</sub>) were a discrete molecule with the structure (HO)<sub>2</sub>C=O, it would have a single terminal oxygen atom and should be comparable in acid strength to phosphoric acid (H<sub>3</sub>PO<sub>4</sub>), for which p*K*<sub>a1</sub> = 2.16. Instead, the tabulated value of p*K*<sub>a1</sub> for carbonic acid is 6.35, making it about 10,000 times weaker than expected. As we shall see in [Section 16.6 \"Buffers\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06), however, H<sub>2</sub>CO<sub>3</sub> is only a minor component of the aqueous solutions of CO<sub>2</sub> that are referred to as carbonic acid. Similarly, if phosphorous acid (H<sub>3</sub>PO<sub>3</sub>) actually had the structure (HO)<sub>3</sub>P, it would have no terminal oxygen atoms attached to phosphorous. It would therefore be expected to be about as strong an acid as HOCl (p*K*<sub>a</sub> = 7.40). In fact, the p*K*<sub>a1</sub> for phosphorous acid is 1.30, and the structure of phosphorous acid is (HO)<sub>2</sub>P(=O)H with one H atom directly bonded to P and one P=O bond. Thus the p*K*<sub>a1</sub> for phosphorous acid is similar to that of other oxoacids with one terminal oxygen atom, such as H<sub>3</sub>PO<sub>4</sub>. Fortunately, phosphorous acid is the only common oxoacid in which a hydrogen atom is bonded to the central atom rather than oxygen.

![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/e6b38ba319c5c580e8fb67a7fe94b286.avif)

(src-averill-1-0-ch16-s03-s03-t01)=

Table 16.4 Values of p*K*<sub>a</sub> for Selected Polyprotic Acids and Bases

````````{list-table}
:header-rows: 0

- - **Polyprotic Acids**
  - **Formula**
  - **p** *K* **<sub>a1</sub>**
  - **p** *K* **<sub>a2</sub>**
  - **p** *K* **<sub>a3</sub>**
- - carbonic acid\*
  - "H<sub>2</sub>CO<sub>3</sub>"
  - 6.35
  - 10.33
  -  
- - citric acid
  - HO<sub>2</sub>CCH<sub>2</sub>C(OH)(CO<sub>2</sub>H)CH<sub>2</sub>CO<sub>2</sub>H
  - 3.13
  - 4.76
  - 6.40
- - malonic acid
  - HO<sub>2</sub>CCH<sub>2</sub>CO<sub>2</sub>H
  - 2.85
  - 5.70
  -  
- - oxalic acid
  - HO<sub>2</sub>CCO<sub>2</sub>H
  - 1.25
  - 3.81
  -  
- - phosphoric acid
  - H<sub>3</sub>PO<sub>4</sub>
  - 2.16
  - 7.21
  - 12.32
- - phosphorous acid
  - H<sub>3</sub>PO<sub>3</sub>
  - 1.3
  - 6.70
  -  
- - succinic acid
  - HO<sub>2</sub>CCH<sub>2</sub>CH<sub>2</sub>CO<sub>2</sub>H
  - 4.21
  - 5.64
  -  
- - sulfuric acid
  - H<sub>2</sub>SO<sub>4</sub>
  - −2.0
  - 1.99
  -  
- - sulfurous acid\*
  - "H<sub>2</sub>SO<sub>3</sub>"
  - 1.85
  - 7.21
  -  
- -  
  -  
  -  
  -  
  -  
- - **Polyprotic Bases**
  - **Formula**
  - **p** *K* **<sub>b1</sub>**
  - **p** *K* **<sub>b2</sub>**
  -  
- - ethylenediamine
  - H<sub>2</sub>N(CH<sub>2</sub>)<sub>2</sub>NH<sub>2</sub>
  - 4.08
  - 7.14
  -  
- - piperazine
  - HN(CH<sub>2</sub>CH<sub>2</sub>)<sub>2</sub>NH
  - 4.27
  - 8.67
  -  
- - propylenediamine
  - H<sub>2</sub>N(CH<sub>2</sub>)<sub>3</sub>NH<sub>2</sub>
  - 3.45
  - 5.12
  -  
- - \*H<sub>2</sub>CO<sub>3</sub> and H<sub>2</sub>SO<sub>3</sub> are at best minor components of aqueous solutions of CO<sub>2</sub>(g) and SO<sub>2</sub>(g), respectively, but such solutions are commonly referred to as containing carbonic acid and sulfurous acid, respectively.
  - \*H<sub>2</sub>CO<sub>3</sub> and H<sub>2</sub>SO<sub>3</sub> are at best minor components of aqueous solutions of CO<sub>2</sub>(g) and SO<sub>2</sub>(g), respectively, but such solutions are commonly referred to as containing carbonic acid and sulfurous acid, respectively.
  - \*H<sub>2</sub>CO<sub>3</sub> and H<sub>2</sub>SO<sub>3</sub> are at best minor components of aqueous solutions of CO<sub>2</sub>(g) and SO<sub>2</sub>(g), respectively, but such solutions are commonly referred to as containing carbonic acid and sulfurous acid, respectively.
  - \*H<sub>2</sub>CO<sub>3</sub> and H<sub>2</sub>SO<sub>3</sub> are at best minor components of aqueous solutions of CO<sub>2</sub>(g) and SO<sub>2</sub>(g), respectively, but such solutions are commonly referred to as containing carbonic acid and sulfurous acid, respectively.
  - \*H<sub>2</sub>CO<sub>3</sub> and H<sub>2</sub>SO<sub>3</sub> are at best minor components of aqueous solutions of CO<sub>2</sub>(g) and SO<sub>2</sub>(g), respectively, but such solutions are commonly referred to as containing carbonic acid and sulfurous acid, respectively.

````````

Inductive effects are also observed in organic molecules that contain electronegative substituents. The magnitude of the electron-withdrawing effect depends on both the nature and the number of halogen substituents, as shown by the p*K*<sub>a</sub> values for several acetic acid derivatives:

$$\underset{\text{p}K_{\text{a}}}{\ }\underset{4.76}{\text{CH}_{\text{3}}\text{CO}_{\text{2}}\text{H}} < \underset{2.87}{\text{CH}_{\text{2}}\text{ClCO}_{\text{2}}\text{H}} < \underset{1.35}{\text{CHCl}_{\text{2}}\text{CO}_{\text{2}}\text{H}} < \underset{0.66}{\text{CCl}_{\text{3}}\text{CO}_{\text{2}}\text{H}} < \underset{0.52}{\text{CF}_{\text{3}}\text{CO}_{\text{2}}\text{H}}$$

As you might expect, fluorine, which is more electronegative than chlorine, causes a larger effect than chlorine, and the effect of three halogens is greater than the effect of two or one. Notice from these data that inductive effects can be quite large. For instance, replacing the --CH<sub>3</sub> group of acetic acid by a --CF<sub>3</sub> group results in about a 10,000-fold increase in acidity!

### Example 5

Arrange the compounds of each series in order of increasing acid or base strength.

1.  sulfuric acid \[H<sub>2</sub>SO<sub>4</sub>, or (HO)<sub>2</sub>SO<sub>2</sub>\], fluorosulfonic acid (FSO<sub>3</sub>H, or FSO<sub>2</sub>OH), and sulfurous acid \[H<sub>2</sub>SO<sub>3</sub>, or (HO)<sub>2</sub>SO\]
2.  ammonia (NH<sub>3</sub>), trifluoramine (NF<sub>3</sub>), and hydroxylamine (NH<sub>2</sub>OH)

The structures are shown here.

![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/f30afdb9ff3120fa608040e4a462ff3b.avif)

**Given:** series of compounds

**Asked for:** relative acid or base strengths

**Strategy:**

Use relative bond strengths, the stability of the conjugate base, and inductive effects to arrange the compounds in order of increasing tendency to ionize in aqueous solution.

**Solution:**

1.  Although both sulfuric acid and sulfurous acid have two --OH groups, the sulfur atom in sulfuric acid is bonded to two terminal oxygen atoms versus one in sulfurous acid. Because oxygen is highly electronegative, sulfuric acid is the stronger acid because the negative charge on the anion is stabilized by the additional oxygen atom. In comparing sulfuric acid and fluorosulfonic acid, we note that fluorine is more electronegative than oxygen. Thus replacing an --OH by --F will remove *more* electron density from the central S atom, which will, in turn, remove electron density from the S--OH bond and the O--H bond. Because its O--H bond is weaker, FSO<sub>3</sub>H is a stronger acid than sulfuric acid. The predicted order of acid strengths given here is confirmed by the measured p*K*<sub>a</sub> values for these acids:

    $$\underset{\text{p}K_{\text{a}}}{\,}\underset{1.85}{\text{H}_{2}\text{SO}_{3}} < \underset{- 2}{\text{H}_{2}\text{SO}_{4}} < \underset{- 10}{\text{FSO}_{3}\text{H}}$$

2.  The structures of both trifluoramine and hydroxylamine are similar to that of ammonia. In trifluoramine, all of the hydrogen atoms in NH<sub>3</sub> are replaced by fluorine atoms, whereas in hydroxylamine, one hydrogen atom is replaced by OH. Replacing the three hydrogen atoms by fluorine will withdraw electron density from N, making the lone electron pair on N less available to bond to an H<sup>+</sup> ion. Thus NF<sub>3</sub> is predicted to be a much weaker base than NH<sub>3</sub>. Similarly, because oxygen is more electronegative than hydrogen, replacing one hydrogen atom in NH<sub>3</sub> by OH will make the amine less basic. Because oxygen is less electronegative than fluorine and only one hydrogen atom is replaced, however, the effect will be smaller. The predicted order of increasing base strength shown here is confirmed by the measured p*K*<sub>b</sub> values:

    $$\underset{\text{p}K_{\text{b}}}{\,\ }\underset{-}{\text{NF}_{3}} < < \underset{8.06}{\text{NH}_{2}\text{OH}} < \underset{4.75}{\text{NH}_{3}}$$

    Trifluoramine is such a weak base that it does not react with aqueous solutions of strong acids. Hence its base ionization constant has not been measured.

Exercise

Arrange the compounds of each series in order of

1.  decreasing acid strength: H<sub>3</sub>PO<sub>4</sub>, CH<sub>3</sub>PO<sub>3</sub>H<sub>2</sub>, and HClO<sub>3</sub>.
2.  increasing base strength: CH<sub>3</sub>S<sup>−</sup>, OH<sup>−</sup>, and CF<sub>3</sub>S<sup>−</sup>.

**Answer:**

1.  HClO<sub>3</sub> \> CH<sub>3</sub>PO<sub>3</sub>H<sub>2</sub> \> H<sub>3</sub>PO<sub>4</sub>
2.  CF<sub>3</sub>S<sup>−</sup> \< CH<sub>3</sub>S<sup>−</sup> \< OH<sup>−</sup>

````````````{important} Summary

The acid--base strength of a molecule depends strongly on its structure. The weaker the A--H or B--H<sup>+</sup> bond, the more likely it is to dissociate to form an H<sup>+</sup> ion. In addition, any factor that stabilizes the lone pair on the conjugate base favors the dissociation of H<sup>+</sup>, making the conjugate acid a stronger acid. Atoms or groups of atoms elsewhere in a molecule can also be important in determining acid or base strength through an *inductive effect*, which can weaken an O--H bond and allow hydrogen to be more easily lost as H<sup>+</sup> ions.

````````````

````````````{important} Key Takeaway

- Inductive effects and charge delocalization significantly influence the acidity or basicity of a compound.

````````````

### Conceptual Problems

1.  [Section 16.3 \"Molecular Structure and Acid--Base Strength\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s03) presented several factors that affect the relative strengths of acids and bases. For each pair, identify the most important factor in determining which is the stronger acid or base in aqueous solution.

    1.  CH<sub>3</sub>CCl<sub>2</sub>CH<sub>2</sub>CO<sub>2</sub>H versus CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CO<sub>2</sub>H
    2.  CH<sub>3</sub>CO<sub>2</sub>H versus CH<sub>3</sub>CH<sub>2</sub>OH
    3.  HClO versus HBrO
    4.  CH<sub>3</sub>C(=O)NH<sub>2</sub> versus CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub>
    5.  H<sub>3</sub>AsO<sub>4</sub> versus H<sub>3</sub>AsO<sub>3</sub>

2.  The stability of the conjugate base is an important factor in determining the strength of an acid. Which would you expect to be the stronger acid in aqueous solution---C<sub>6</sub>H<sub>5</sub>NH<sub>3</sub><sup>+</sup> or NH<sub>4</sub><sup>+</sup>? Justify your reasoning.

3.  Explain why H<sub>2</sub>Se is a weaker acid than HBr.

4.  Arrange the following in order of decreasing acid strength in aqueous solution: H<sub>3</sub>PO<sub>4</sub>, CH<sub>3</sub>PO<sub>3</sub>H<sub>2</sub>, and HClO<sub>3</sub>.

5.  Arrange the following in order of increasing base strength in aqueous solution: CH<sub>3</sub>S<sup>−</sup>, OH<sup>−</sup>, and CF<sub>3</sub>S<sup>−</sup>.

6.  Arrange the following in order of increasing acid strength in aqueous solution: HClO<sub>2</sub>, HNO<sub>2</sub>, and HNO<sub>3</sub>.

7.  Do you expect H<sub>2</sub>SO<sub>3</sub> or H<sub>2</sub>SeO<sub>3</sub> to be the stronger acid? Why?

8.  Give a plausible explanation for why CF<sub>3</sub>OH is a stronger acid than CH<sub>3</sub>OH in aqueous solution. Do you expect CHCl<sub>2</sub>CH<sub>2</sub>OH to be a stronger or a weaker acid than CH<sub>3</sub>OH? Why?

9.  Do you expect Cl<sub>2</sub>NH or NH<sub>3</sub> to be the stronger base in aqueous solution? Why?

### Answers

1.  

2.  

3.  

4.  

5.  CF<sub>3</sub>S<sup>−</sup> \< CH<sub>3</sub>S<sup>−</sup> \< OH<sup>−</sup> (strongest base)

6.  

7.  

8.  

9.  NH<sub>3</sub>; Cl atoms withdraw electron density from N in Cl<sub>2</sub>NH.

(src-averill-1-0-ch16-s04)=

## 16.4 Quantitative Aspects of Acid--Base Equilibriums

````````````{note} Learning Objective

1.  To use *K*<sub>a</sub> and *K*<sub>b</sub> values to calculate the percent ionization and the pH of a solution of an acid or a base.

````````````

This section presents a quantitative approach to analyzing acid--base equilibriums. You will learn how to determine the values of *K*<sub>a</sub> and *K*<sub>b</sub>, how to use *K*<sub>a</sub> or *K*<sub>b</sub> to calculate the percent ionization and the pH of an aqueous solution of an acid or a base, and how to calculate the equilibrium constant for the reaction of an acid with a base from the *K*<sub>a</sub> and *K*<sub>b</sub> of the reactants.

### Determining *K*<sub>a</sub> and *K*<sub>b</sub>

The ionization constants *K*<sub>a</sub> and *K*<sub>b</sub> are equilibrium constants that are calculated from experimentally measured concentrations, just like the equilibrium constants discussed in [Chapter 15 \"Chemical Equilibrium\"](/chapters/ch-15-chemical-equilibrium.md#src-averill-1-0-ch15). Before proceeding further, it is important to understand exactly what is meant when we describe the concentration of an aqueous solution of a weak acid or a weak base. Suppose, for example, we have a bottle labeled 1.0 M acetic acid or 1.0 M ammonia. As you learned in [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04), such a solution is usually prepared by dissolving 1.0 mol of acetic acid or ammonia in water and adding enough water to give a final volume of exactly 1.0 L. If, however, we were to list the actual concentrations of all the species present in either solution, we would find that *none* of the values is exactly 1.0 M because a weak acid such as acetic acid or a weak base such as ammonia always reacts with water to some extent. The extent of the reaction depends on the *K*<sub>a</sub> or the *K*<sub>b</sub>, the concentration of the acid or the base, and the temperature. Consequently, only the *total concentration* of both the ionized and unionized species is equal to 1.0 M.

The *analytical concentration* (*C*) is defined as the *total* concentration of all forms of an acid or a base that are present in solution, regardless of their state of protonation. Thus a "1.0 M" solution of acetic acid has an analytical concentration of 1.0 M, which is the sum of the *actual* concentrations of unionized acetic acid (CH<sub>3</sub>CO<sub>2</sub>H) and the ionized form (CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>):

Equation 16.38

$$C_{\text{CH}_{3}\text{CO}_{2}\text{H}} = \lbrack\text{CH}_{3}\text{CO}_{2}\text{H}\rbrack + \lbrack\text{CH}_{3}\text{CO}_{2}{}^{-}\rbrack$$

As we shall see shortly, if we know the analytical concentration and the *K*<sub>a</sub>, we can calculate the actual values of \[CH<sub>3</sub>CO<sub>2</sub>H\] and \[CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>\].

The equilibrium equations for the reaction of acetic acid and ammonia with water are as follows:

Equation 16.39

$$K_{\text{a}} = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{CH}_{3}\text{CO}_{2}{}^{-}\rbrack}{\lbrack\text{CH}_{3}\text{CO}_{2}\text{H}\rbrack}$$

Equation 16.40

$$K_{\text{b}} = \frac{\lbrack\text{NH}_{4}{}^{+}\rbrack\lbrack\text{OH}^{-}\rbrack}{\lbrack\text{NH}_{3}\rbrack}$$

where *K*<sub>a</sub> and *K*<sub>b</sub> are the ionization constants for acetic acid and ammonia, respectively. In addition to the analytical concentration of the acid (or the base), we must have a way to measure the concentration of at least *one* of the species in the equilibrium constant expression to determine the *K*<sub>a</sub> (or the *K*<sub>b</sub>). There are two common ways to obtain the concentrations: (1) measure the electrical conductivity of the solution, which is related to the total concentration of ions present, and (2) measure the pH of the solution, which gives \[H<sup>+</sup>\] or \[OH<sup>−</sup>\].

Example 6 and Example 7 illustrate the procedure for determining *K*<sub>a</sub> for a weak acid and *K*<sub>b</sub> for a weak base. In both cases, we will follow the procedure developed in [Chapter 15 \"Chemical Equilibrium\"](/chapters/ch-15-chemical-equilibrium.md#src-averill-1-0-ch15): the analytical concentration of the acid or the base is the *initial* concentration, and the stoichiometry of the reaction with water determines the *change* in concentrations. The *final* concentrations of all species are calculated from the initial concentrations and the changes in the concentrations. Inserting the final concentrations into the equilibrium constant expression enables us to calculate the *K*<sub>a</sub> or the *K*<sub>b</sub>.

### Example 6

Electrical conductivity measurements indicate that 0.42% of the acetic acid molecules in a 1.00 M solution are ionized at 25°C. Calculate *K*<sub>a</sub> and p*K*<sub>a</sub> for acetic acid at this temperature.

**Given:** analytical concentration and percent ionization

**Asked for:** *K*<sub>a</sub> and p*K*<sub>a</sub>

**Strategy:**

**A** Write the balanced equilibrium equation for the reaction and derive the equilibrium constant expression.

**B** Use the data given and the stoichiometry of the reaction to construct a table showing the initial concentrations, the changes in concentrations, and the final concentrations for all species in the equilibrium constant expression.

**C** Substitute the final concentrations into the equilibrium constant expression and calculate the *K*<sub>a</sub>. Take the negative logarithm of *K*<sub>a</sub> to obtain the p*K*<sub>a</sub>.

**Solution:**

**A** The balanced equilibrium equation for the dissociation of acetic acid is as follows:

$$\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} \right.$$

and the equilibrium constant expression is as follows:

$$K_{\text{a}} = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{CH}_{3}\text{CO}_{2}{}^{-}\rbrack}{\lbrack\text{CH}_{3}\text{CO}_{2}\text{H}\rbrack}$$

**B** To calculate the *K*<sub>a</sub>, we need to know the equilibrium concentrations of CH<sub>3</sub>CO<sub>2</sub>H, CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>, and H<sup>+</sup>. The most direct way to do this is to construct a table that lists the initial concentrations and the changes in concentrations that occur during the reaction to give the final concentrations, using the procedure introduced in [Chapter 15 \"Chemical Equilibrium\"](/chapters/ch-15-chemical-equilibrium.md#src-averill-1-0-ch15). The initial concentration of unionized acetic acid (\[CH<sub>3</sub>CO<sub>2</sub>H\]<sub>i</sub>) is the analytical concentration, 1.00 M, and the initial acetate concentration (\[CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>\]<sub>i</sub>) is zero. The initial concentration of H<sup>+</sup> is not zero, however; \[H<sup>+</sup>\]<sub>i</sub> is 1.00 × 10<sup>−7</sup> M due to the autoionization of water. The measured percent ionization tells us that 0.42% of the acetic acid molecules are ionized at equilibrium. Consequently, the change in the concentration of acetic acid is Δ\[CH<sub>3</sub>CO<sub>2</sub>H\] = −(4.2 × 10<sup>−3</sup>)(1.00 M) = −0.0042 M. Conversely, the change in the acetate concentration is Δ\[CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>\] = +0.0042 M because every 1 mol of acetic acid that ionizes gives 1 mol of acetate. Because one proton is produced for each acetate ion formed, Δ\[H<sup>+</sup>\] = +0.0042 M as well. These results are summarized in the following table.

````````{list-table}
:header-rows: 2

- - $\left. \text{CH}_{3}\text{CO}_{2}\text{H}\text{(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} \right.$
  - $\left. \text{CH}_{3}\text{CO}_{2}\text{H}\text{(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} \right.$
  - $\left. \text{CH}_{3}\text{CO}_{2}\text{H}\text{(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} \right.$
  - $\left. \text{CH}_{3}\text{CO}_{2}\text{H}\text{(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} \right.$
- -  
  - \[CH<sub>3</sub>CO<sub>2</sub>H\]
  - \[H<sup>+</sup>\]
  - \[CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>\]
- - initial
  - 1.00
  - 1.00 × 10<sup>−7</sup>
  - 0
- - change
  - −0.0042
  - +0.0042
  - +0.0042
- - final
  -  
  -  
  -  

````````

The final concentrations of all species are therefore as follows:

$$\begin{array}{l}
{{\lbrack\text{CH}_{3}\text{CO}_{2}\text{H}\rbrack}_{\text{f}} = {\lbrack\text{CH}_{3}\text{CO}_{2}\text{H}\rbrack}_{\text{i}} + \Delta\lbrack\text{CH}_{3}\text{CO}_{2}\text{H}\rbrack = 1.00\text{~M} + ( - 0.0042\text{~M}) = 1.00\text{~M}} \\
{{\lbrack\text{CH}_{3}\text{CO}_{2}{}^{-}\rbrack}_{\text{f}} = {\lbrack\text{CH}_{3}\text{CO}_{2}{}^{-}\rbrack}_{\text{i}} + \Delta\lbrack\text{CH}_{3}\text{CO}_{2}{}^{-}\rbrack = 0\text{~M} + ( + 0.0042\text{~M}) = 0.0042\text{~M}} \\
{{\lbrack\text{H}^{+}\rbrack}_{\text{f}} = {\lbrack\text{H}^{+}\rbrack}_{\text{i}} + \Delta\lbrack\text{H}^{+}\rbrack = 1.00 \times 10^{- 7}\text{~M} + ( + 0.0042\text{~M}) = 0.0042\text{~M}}
\end{array}$$

**C** We can now calculate *K*<sub>a</sub> by inserting the final concentrations into the equilibrium constant expression:

$$K_{\text{a}} = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{CH}_{3}\text{CO}_{2}{}^{-}\rbrack}{\lbrack\text{CH}_{3}\text{CO}_{2}\text{H}\rbrack} = \frac{(0.0042)(0.0042)}{1.00} = 1.8 \times 10^{- 5}$$

The p*K*<sub>a</sub> is the negative logarithm of *K*<sub>a</sub>: p*K*<sub>a</sub> = −log *K*<sub>a</sub> = −log(1.8 × 10<sup>−5</sup>) = 4.74.

Exercise

Picric acid is the common name for 2,4,6-trinitrophenol, a derivative of phenol (C<sub>6</sub>H<sub>5</sub>OH) in which three H atoms are replaced by nitro (--NO<sub>2</sub>) groups. The presence of the nitro groups removes electron density from the phenyl ring, making picric acid a much stronger acid than phenol (p*K*<sub>a</sub> = 9.99). The nitro groups also make picric acid potentially explosive, as you might expect based on its chemical similarity to 2,4,6-trinitrotoluene, better known as TNT. A 0.20 M solution of picric acid is 73% ionized at 25°C. Calculate *K*<sub>a</sub> and p*K*<sub>a</sub> for picric acid.

![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/c974919c3a52b0b5253123325194e79d.avif)

**Answer:** *K*<sub>a</sub> = 0.39; p*K*<sub>a</sub> = 0.41

### Example 7

A 1.0 M aqueous solution of ammonia has a pH of 11.63 at 25°C. Calculate *K*<sub>b</sub> and p*K*<sub>b</sub> for ammonia.

**Given:** analytical concentration and pH

**Asked for:** *K*<sub>b</sub> and p*K*<sub>b</sub>

**Strategy:**

**A** Write the balanced equilibrium equation for the reaction and derive the equilibrium constant expression.

**B** Use the data given and the stoichiometry of the reaction to construct a table showing the initial concentrations, the changes in concentrations, and the final concentrations for all species in the equilibrium constant expression.

**C** Substitute the final concentrations into the equilibrium constant expression and calculate the *K*<sub>b</sub>. Take the negative logarithm of *K*<sub>b</sub> to obtain the p*K*<sub>b</sub>.

**Solution:**

**A** The balanced equilibrium equation for the reaction of ammonia with water is as follows:

$$\left. \text{NH}_{3}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{NH}_{4}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$$

and the equilibrium constant expression is as follows:

$$K_{\text{b}} = \frac{\lbrack\text{NH}_{4}{}^{+}\rbrack\lbrack\text{OH}^{-}\rbrack}{\lbrack\text{NH}_{3}\rbrack}$$

Remember that water does not appear in the equilibrium constant expression for *K*<sub>b</sub>.

**B** To calculate *K*<sub>b</sub>, we need to know the equilibrium concentrations of NH<sub>3</sub>, NH<sub>4</sub><sup>+</sup>, and OH<sup>−</sup>. The initial concentration of NH<sub>3</sub> is the analytical concentration, 1.0 M, and the initial concentrations of NH<sub>4</sub><sup>+</sup> and OH<sup>−</sup> are 0 M and 1.00 × 10<sup>−7</sup> M, respectively. In this case, we are given the pH of the solution, which allows us to calculate the final concentration of one species (OH<sup>−</sup>) directly, rather than the change in concentration. Recall that p*K*<sub>w</sub> = pH + pOH = 14.00 at 25°C. Thus pOH = 14.00 − pH = 14.00 − 11.63 = 2.37, and \[OH<sup>−</sup>\]<sub>f</sub> = 10<sup>−2.37</sup> = 4.3 × 10<sup>−3</sup> M. Our data thus far are listed in the following table.

````````{list-table}
:header-rows: 2

- - $\left. \text{NH}_{3}\text{(aq)}\rightleftharpoons\text{NH}_{4}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
  - $\left. \text{NH}_{3}\text{(aq)}\rightleftharpoons\text{NH}_{4}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
  - $\left. \text{NH}_{3}\text{(aq)}\rightleftharpoons\text{NH}_{4}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
  - $\left. \text{NH}_{3}\text{(aq)}\rightleftharpoons\text{NH}_{4}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
- -  
  - \[NH<sub>3</sub>\]
  - \[NH<sub>4</sub><sup>+</sup>\]
  - \[OH<sup>−</sup>\]
- - initial
  - 1.0
  - 0
  - 1.00 × 10<sup>−7</sup>
- - change
  -  
  -  
  -  
- - final
  -  
  -  
  - 4.3 × 10<sup>−3</sup>

````````

The final \[OH<sup>−</sup>\] is much greater than the initial \[H<sup>+</sup>\], so the change in \[OH<sup>−</sup>\] is as follows:

Δ\[OH<sup>−</sup>\] = (4.3 × 10<sup>−3</sup> M) − (1.00 × 10<sup>−7</sup> M) ≈ 4.3 × 10<sup>−3</sup> M

The stoichiometry of the reaction tells us that 1 mol of NH<sub>3</sub> is converted to NH<sub>4</sub><sup>+</sup> for each 1 mol of OH<sup>−</sup> formed, so

Δ\[NH<sub>4</sub><sup>+</sup>\] = +4.3 × 10<sup>−3</sup> M and Δ\[NH<sub>3</sub>\] = −4.3 ×10<sup>−3</sup> M

We can now insert these values for the changes in concentrations into the table, which enables us to complete the table.

````````{list-table}
:header-rows: 2

- - $\left. \text{H}_{2}\text{O(l)} + \text{NH}_{3}\text{(aq)}\rightleftharpoons\text{NH}_{4}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
  - $\left. \text{H}_{2}\text{O(l)} + \text{NH}_{3}\text{(aq)}\rightleftharpoons\text{NH}_{4}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
  - $\left. \text{H}_{2}\text{O(l)} + \text{NH}_{3}\text{(aq)}\rightleftharpoons\text{NH}_{4}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
  - $\left. \text{H}_{2}\text{O(l)} + \text{NH}_{3}\text{(aq)}\rightleftharpoons\text{NH}_{4}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
- -  
  - \[NH<sub>3</sub>\]
  - \[NH<sub>4</sub><sup>+</sup>\]
  - \[OH<sup>−</sup>\]
- - initial
  - 1.0
  - 0
  - 1.00 × 10<sup>−7</sup>
- - change
  - −4.3 × 10<sup>−3</sup>
  - +4.3 × 10<sup>−3</sup>
  - +4.3 × 10<sup>−3</sup>
- - final
  - 1.0
  - 4.3 × 10<sup>−3</sup>
  - 4.3 × 10<sup>−3</sup>

````````

**C** Inserting the final concentrations into the equilibrium constant expression gives *K*<sub>b</sub>:

$$K_{\text{b}} = \frac{\lbrack\text{NH}_{4}{}^{+}\rbrack\lbrack\text{OH}^{-}\rbrack}{\lbrack\text{NH}_{3}\rbrack} = \frac{{(4.3 \times 10^{- 3})}^{2}}{1.0} = 1.8 \times 10^{- 5}$$

and p*K*<sub>b</sub> = −log *K*<sub>b</sub> = 4.74.

The *K*<sub>b</sub> and the p*K*<sub>b</sub> for ammonia are almost exactly the same as the *K*<sub>a</sub> and the p*K*<sub>a</sub> for acetic acid at 25°C. In other words, ammonia is almost exactly as strong a base as acetic acid is an acid. Consequently, the extent of the ionization reaction in an aqueous solution of ammonia at a given concentration is the same as in an aqueous solution of acetic acid at the same concentration.

Exercise

The pH of a 0.050 M solution of pyridine (C<sub>6</sub>H<sub>5</sub>N) is 8.96 at 25°C. Calculate *K*<sub>b</sub> and p*K*<sub>b</sub> for pyridine.

![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/99ee5e20d083214de220d4507fefefc0.avif)

 

**Answer:** *K*<sub>b</sub> = 1.7 × 10<sup>−9</sup>; p*K*<sub>b</sub> = 8.77

### Calculating Percent Ionization from *K*<sub>a</sub> or *K*<sub>b</sub>

When carrying out a laboratory analysis, chemists frequently need to know the concentrations of all species in solution. Because the reactivity of a weak acid or a weak base is usually very different from the reactivity of its conjugate base or acid, we often need to know the percent ionization of a solution of an acid or a base to understand a chemical reaction. The percent ionization is defined as follows:

(src-averill-1-0-ch16-s04-s02-eq01)=

Equation 16.41

$$\text{percent~ionization~}ο\text{f~acid} = \frac{\lbrack\text{H}^{+}\rbrack}{C_{\text{HA}}} \times 100$$

(src-averill-1-0-ch16-s04-s02-eq02)=

Equation 16.42

$$\text{percent~ionization~}ο\text{f~base} = \frac{\lbrack\text{OH}^{-}\rbrack}{C_{\text{B}}} \times 100$$

One way to determine the concentrations of species in solutions of weak acids and bases is a variation of the tabular method we used previously to determine *K*<sub>a</sub> and *K*<sub>b</sub> values. As a demonstration, we will calculate the concentrations of all species and the percent ionization in a 0.150 M solution of formic acid at 25°C. The data in [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01) show that formic acid (*K*<sub>a</sub> = 1.8 × 10<sup>−4</sup> at 25°C) is a slightly stronger acid than acetic acid. The equilibrium equation for the ionization of formic acid in water is as follows:

Equation 16.43

$$\left. \text{HCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{2}{}^{-}\text{(aq)} \right.$$

and the equilibrium constant expression for this reaction is as follows:

Equation 16.44

$$K_{\text{a}} = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{HCO}_{2}{}^{-}\rbrack}{\lbrack\text{HCO}_{2}\text{H}\rbrack}$$

We set the initial concentration of HCO<sub>2</sub>H equal to 0.150 M, and that of HCO<sub>2</sub><sup>−</sup> is 0 M. The initial concentration of H<sup>+</sup> is 1.00 × 10<sup>−7</sup> M due to the autoionization of water. Because the equilibrium constant for the ionization reaction is small, the equilibrium will lie to the left, favoring the unionized form of the acid. Hence we can define *x* as the amount of formic acid that dissociates.

If the change in \[HCO<sub>2</sub>H\] is −*x*, then the change in \[H<sup>+</sup>\] and \[HCO<sub>2</sub><sup>−</sup>\] is +*x*. The final concentration of each species is the sum of its initial concentration and the change in concentration, as summarized in the following table.

````````{list-table}
:header-rows: 2

- - $\left. \text{HCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{2}{}^{-}\text{(aq)} \right.$
  - $\left. \text{HCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{2}{}^{-}\text{(aq)} \right.$
  - $\left. \text{HCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{2}{}^{-}\text{(aq)} \right.$
  - $\left. \text{HCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{2}{}^{-}\text{(aq)} \right.$
- -  
  - \[HCO<sub>2</sub>H\]
  - \[H<sup>+</sup>\]
  - \[HCO<sub>2</sub><sup>−</sup>\]
- - initial
  - 0.150
  - 1.00 × 10<sup>−7</sup>
  - 0
- - change
  - −*x*
  - \+*x*
  - \+*x*
- - final
  - (0.150 − *x*)
  - (1.00 × 10<sup>−7</sup> + *x*)
  - *x*

````````

We can calculate *x* by substituting the final concentrations from the table into the equilibrium constant expression:

$$K_{\text{a}} = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{HCO}_{2}{}^{-}\rbrack}{\lbrack\text{HCO}_{2}\text{H}\rbrack} = \frac{(1.00 \times 10^{- 7} + x)x}{0.150 - x}$$

Because the ionization constant *K*<sub>a</sub> is small, *x* is likely to be small compared with the initial concentration of formic acid: (0.150 − *x*) M ≈ 0.150 M. Moreover, \[H<sup>+</sup>\] due to the autoionization of water (1.00 × 10<sup>−7</sup> M) is likely to be negligible compared with \[H<sup>+</sup>\] due to the dissociation of formic acid: (1.00 × 10<sup>−7</sup> + *x*) M ≈ *x* M. Inserting these values into the equilibrium constant expression and solving for *x*,

$$\begin{array}{rcl}
K_{\text{a}} & {= \frac{x^{2}}{0.150}} & {= 1.8 \times 10^{- 4}} \\
 & x & {= 5.2 \times 10^{- 3}}
\end{array}$$

We can now calculate the concentrations of the species present in a 0.150 M formic acid solution by inserting this value of *x* into the expressions in the last line of the table:

$$\begin{aligned}
{\lbrack\text{HCO}_{2}\text{H}\rbrack} & {= (0.150 - x)\text{~M} = 0.145\text{~M}} \\
{\lbrack\text{HCO}_{2}\rbrack} & {= x = 5.2 \times 10^{- 3}\text{~M}} \\
{\lbrack\text{H}^{+}\rbrack} & {= (1.00 \times 10^{- 7} + x)\text{~M} = 5.2 \times 10^{- 3}\text{~M}}
\end{aligned}$$

Thus the pH of the solution is --log(5.2 × 10<sup>−3</sup>) = 2.28. We can also use these concentrations to calculate the fraction of the original acid that is ionized. In this case, the percent ionization is the ratio of \[H<sup>+</sup>\] (or \[HCO<sub>2</sub><sup>−</sup>\]) to the analytical concentration, multiplied by 100 to give a percentage:

$$\text{percent~ionization} = \frac{\lbrack\text{H}^{+}\rbrack}{C_{\text{HA}}} \times 100 = \frac{5.2 \times 10^{- 3}\text{~M}}{0.150} \times 100 = 3.5\%$$

*Always check to make sure that any simplifying assumption was valid.* As a general rule of thumb, approximations such as those used here are valid *only* if the quantity being neglected is no more than about 5% of the quantity to which it is being added or from which it is being subtracted. If the quantity that was neglected is much greater than about 5%, then the approximation is probably not valid, and you should go back and solve the problem using the quadratic formula. In the previous demonstration, both simplifying assumptions were justified: the percent ionization is only 3.5%, which is well below the approximately 5% limit, and the 1.00 × 10<sup>−7</sup> M \[H<sup>+</sup>\] due to the autoionization of water is much, much less than the 5.2 × 10<sup>−3</sup> M \[H<sup>+</sup>\] due to the ionization of formic acid.

As a general rule, the \[H<sup>+</sup>\] contribution due to the autoionization of water can be ignored as long as the product of the acid or the base ionization constant and the analytical concentration of the acid or the base is at least 10 times greater than the \[H<sup>+</sup>\] or \[OH<sup>−</sup>\] from the autoionization of water---that is, if

(src-averill-1-0-ch16-s04-s02-eq05)=

Equation 16.45

*K*<sub>a</sub>*C*<sub>HA</sub> ≥ 10(1.00 × 10<sup>−7</sup>) = 1.0 × 10<sup>−6</sup>

or

(src-averill-1-0-ch16-s04-s02-eq06)=

Equation 16.46

*K*<sub>b</sub>*C*<sub>B</sub> ≥ 10(1.00 × 10<sup>−7</sup>) = 1.0 × 10<sup>−6</sup>

By substituting the appropriate values for the formic acid solution into [Equation 16.45](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s02-eq05), we see that the simplifying assumption is valid in this case:

Equation 16.47

*K*<sub>a</sub>*C*<sub>HA</sub> = (1.8 × 10<sup>−4</sup>)(0.150) = 2.7 × 10<sup>−5</sup> \> 1.0 × 10<sup>−6</sup>

Doing this simple calculation before solving this type of problem saves time and allows you to write simplified expressions for the final concentrations of the species present. In practice, it is necessary to include the \[H<sup>+</sup>\] contribution due to the autoionization of water only for extremely dilute solutions of very weak acids or bases.

Example 8 illustrates how the procedure outlined previously can be used to calculate the pH of a solution of a weak base.

### Example 8

Calculate the pH and percent ionization of a 0.225 M solution of ethylamine (CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub>), which is used in the synthesis of some dyes and medicines. The p*K*<sub>b</sub> of ethylamine is 3.19 at 20°C.

**Given:** concentration and p*K*<sub>b</sub>

**Asked for:** pH and percent ionization

**Strategy:**

**A** Write the balanced equilibrium equation for the reaction and the equilibrium constant expression. Calculate *K*<sub>b</sub> from p*K*<sub>b</sub>.

**B** Use [Equation 16.45](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s02-eq05) to see whether you can ignore \[H<sup>+</sup>\] due to the autoionization of water. Then use a tabular format to write expressions for the final concentrations of all species in solution. Substitute these values into the equilibrium equation and solve for \[OH<sup>−</sup>\]. Use [Equation 16.42](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s02-eq02) to calculate the percent ionization.

**C** Use the relationship *K*<sub>w</sub> = \[OH<sup>−</sup>\]\[H<sup>+</sup>\] to obtain \[H<sup>+</sup>\]. Then calculate the pH of the solution.

**Solution:**

**A** We begin by writing the balanced equilibrium equation for the reaction:

$$\left. \text{CH}_{3}\text{CH}_{2}\text{NH}_{2}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{CH}_{3}\text{CH}_{2}\text{NH}_{3}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$$

The corresponding equilibrium constant expression is as follows:

$$K_{\text{b}} = \frac{\lbrack\text{CH}_{3}\text{CH}_{2}\text{NH}_{3}{}^{+}\rbrack\lbrack\text{OH}^{-}\rbrack}{\lbrack\text{CH}_{3}\text{CH}_{2}\text{NH}_{2}\rbrack}$$

From the p*K*<sub>b</sub>, we have *K*<sub>b</sub> = 10<sup>−3.19</sup> = 6.5 × 10<sup>−4</sup>.

**B** To calculate the pH, we need to determine the H<sup>+</sup> concentration. Unfortunately, H<sup>+</sup> does not appear in either the chemical equation or the equilibrium constant expression. However, \[H<sup>+</sup>\] and \[OH<sup>−</sup>\] in an aqueous solution are related by *K*<sub>w</sub> = \[H<sup>+</sup>\]\[OH<sup>−</sup>\]. Hence if we can determine \[OH<sup>−</sup>\], we can calculate \[H<sup>+</sup>\] and then the pH. The initial concentration of CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub> is 0.225 M, and the initial \[OH<sup>−</sup>\] is 1.00 × 10<sup>−7</sup> M. Because ethylamine is a weak base, the extent of the reaction will be small, and it makes sense to let *x* equal the amount of CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub> that reacts with water. The change in \[CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub>\] is therefore −*x*, and the change in both \[CH<sub>3</sub>CH<sub>2</sub>NH<sub>3</sub><sup>+</sup>\] and \[OH<sup>−</sup>\] is +*x*. To see whether the autoionization of water can safely be ignored, we substitute *K*<sub>b</sub> and *C*<sub>B</sub> into [Equation 16.46](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s02-eq06):

*K*<sub>b</sub>*C*<sub>B</sub> = (6.5 × 10<sup>−4</sup>)(0.225) = 1.5 × 10<sup>−4</sup> \> 1.0 × 10<sup>−6</sup>

Thus the simplifying assumption is valid, and we will not include \[OH<sup>−</sup>\] due to the autoionization of water in our calculations.

````````{list-table}
:header-rows: 2

- - $\left. \text{H}_{2}\text{O(1)} + \text{CH}_{3}\text{CH}_{2}\text{NH}_{2}\text{(aq)}\rightleftharpoons\text{CH}_{3}\text{CH}_{2}\text{NH}_{3}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
  - $\left. \text{H}_{2}\text{O(1)} + \text{CH}_{3}\text{CH}_{2}\text{NH}_{2}\text{(aq)}\rightleftharpoons\text{CH}_{3}\text{CH}_{2}\text{NH}_{3}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
  - $\left. \text{H}_{2}\text{O(1)} + \text{CH}_{3}\text{CH}_{2}\text{NH}_{2}\text{(aq)}\rightleftharpoons\text{CH}_{3}\text{CH}_{2}\text{NH}_{3}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
  - $\left. \text{H}_{2}\text{O(1)} + \text{CH}_{3}\text{CH}_{2}\text{NH}_{2}\text{(aq)}\rightleftharpoons\text{CH}_{3}\text{CH}_{2}\text{NH}_{3}{}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$
- -  
  - \[CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub>\]
  - \[CH<sub>3</sub>CH<sub>2</sub>NH<sub>3</sub><sup>+</sup>\]
  - \[OH<sup>−</sup>\]
- - initial
  - 0.225
  - 0
  - 1.00 × 10<sup>−7</sup>
- - change
  - −*x*
  - \+*x*
  - \+*x*
- - final
  - (0.225 − *x*)
  - *x*
  - *x*

````````

Substituting the quantities from the last line of the table into the equilibrium constant expression,

$$K_{\text{b}} = \frac{\lbrack\text{CH}_{3}\text{CH}_{2}\text{NH}_{3}{}^{+}\rbrack\lbrack\text{OH}^{-}\rbrack}{\lbrack\text{CH}_{3}\text{CH}_{2}\text{NH}_{2}\rbrack} = \frac{(x)(x)}{0.225 - x} = 6.5 \times 10^{- 4}$$

As before, we assume the amount of CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub> that ionizes is small compared with the initial concentration, so \[CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub>\]<sub>f</sub> = 0.225 − *x* ≈ 0.225. With this assumption, we can simplify the equilibrium equation and solve for *x*:

$$\begin{array}{rcl}
K_{\text{b}} & {= \frac{x^{2}}{0.225}} & {= 6.5 \times 10^{- 4}} \\
 & x & {= 0.012 = {\lbrack\text{CH}_{3}\text{CH}_{2}\text{NH}_{3}{}^{+}\rbrack}_{\text{f}} = {\lbrack\text{OH}^{-}\rbrack}_{\text{f}}}
\end{array}$$

The percent ionization is therefore

$$\text{percent~ionization} = \frac{\lbrack\text{OH}^{-}\rbrack}{C_{\text{B}}} \times 100 = \frac{0.012\text{~M}}{0.225\text{~M}} \times 100 = 5.4\%$$

which is at the upper limit of the approximately 5% range that can be ignored. The final hydroxide concentration is thus 0.012 M.

**C** We can now determine the \[H<sup>+</sup>\] using the expression for *K*<sub>w</sub>:

$$\begin{aligned}
K_{\text{w}} & {= \lbrack\text{OH}^{-}\rbrack\lbrack\text{H}^{+}\rbrack} \\
{1.01 \times 10^{- 14}} & {= (0.012\text{~M})\lbrack\text{H}^{+}\rbrack} \\
{8.4 \times 10^{- 13}\text{~M}} & {= \lbrack\text{H}^{+}\rbrack}
\end{aligned}$$

The pH of the solution is −log(8.4 × 10<sup>−13</sup>) = 12.08. Alternatively, we could have calculated pOH as −log(0.012) = 1.92 and determined the pH as follows:

$$\begin{aligned}
{\text{pH}\operatorname{~+~}\text{pOH}} & {= \text{p}K_{\text{w}} = 14.00} \\
\text{pH} & {= 14.00 - 1.92 = 12.08}
\end{aligned}$$

The two methods are equivalent.

Exercise

Aromatic amines, in which the nitrogen atom is bonded directly to a phenyl ring (−C<sub>6</sub>H<sub>5</sub>) tend to be much weaker bases than simple alkylamines. For example, aniline (C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub>) has a p*K*<sub>b</sub> of 9.13 at 25°C. What is the pH of a 0.050 M solution of aniline?

**Answer:** 8.78

The previous examples illustrate a key difference between solutions of strong acids and bases and solutions of weak acids and bases. Because strong acids and bases ionize essentially completely in water, the percent ionization is always approximately 100%, regardless of the concentration. In contrast, the percent ionization in solutions of weak acids and bases is small and depends on the analytical concentration of the weak acid or base. As illustrated for benzoic acid in [Figure 16.16 \"The Relationship between the Analytical Concentration of a Weak Acid and Percent Ionization\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s02-f01), the percent ionization of a weak acid or a weak base actually *increases* as its analytical concentration decreases. The percent ionization also increases as the magnitude of *K*<sub>a</sub> and *K*<sub>b</sub> increases.

(src-averill-1-0-ch16-s04-s02-f01)=

Figure 16.16 The Relationship between the Analytical Concentration of a Weak Acid and Percent Ionization

![Figure 16.16 The Relationship between the Analytical Concentration of a Weak Acid and Percent Ionization](/images/section_20/c599c91da014c40b138945694bbf7169.avif)

As shown here for benzoic acid (C<sub>6</sub>H<sub>5</sub>CO<sub>2</sub>H), the percent ionization decreases as the analytical concentration of a weak acid increases.

Unlike the *K*<sub>a</sub> or the *K*<sub>b</sub>, the percent ionization is not a constant for weak acids and bases but depends on *both* the *K*<sub>a</sub> or the *K*<sub>b</sub> *and* the analytical concentration. Consequently, the procedure in Example 8 must be used to calculate the percent ionization and pH for solutions of weak acids and bases. Example 9 and its corresponding exercise demonstrate that the combination of a dilute solution and a relatively large *K*<sub>a</sub> or *K*<sub>b</sub> can give a percent ionization much greater than 5%, making it necessary to use the quadratic equation to determine the concentrations of species in solution.

````````````{important} Note the Pattern

The percent ionization in a solution of a weak acid or a weak base *increases* as the analytical concentration *decreases* and as the *K*<sub>a</sub> or the *K*<sub>b</sub> *increases*.

````````````

### Example 9

Benzoic acid (C<sub>6</sub>H<sub>5</sub>CO<sub>2</sub>H) is used in the food industry as a preservative and medically as an antifungal agent. Its p*K*<sub>a</sub> at 25°C is 4.20, making it a somewhat stronger acid than acetic acid. Calculate the percentage of benzoic acid molecules that are ionized in each solution.

1.  a 0.0500 M solution
2.  a 0.00500 M solution

**Given:** concentrations and p*K*<sub>a</sub>

**Asked for:** percent ionization

**Strategy:**

**A** Write both the balanced equilibrium equation for the ionization reaction and the equilibrium equation ([Equation 16.15](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq02)). Use [Equation 16.25](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq12) to calculate the *K*<sub>a</sub> from the p*K*<sub>a</sub>.

**B** For both the concentrated solution and the dilute solution, use a tabular format to write expressions for the final concentrations of all species in solution. Substitute these values into the equilibrium equation and solve for \[C<sub>6</sub>H<sub>5</sub>CO<sub>2</sub><sup>−</sup>\]<sub>f</sub> for each solution.

**C** Use the values of \[C<sub>6</sub>H<sub>5</sub>CO<sub>2</sub><sup>−</sup>\]<sub>f</sub> and [Equation 16.41](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s02-eq01) to calculate the percent ionization.

**Solution:**

**A** If we abbreviate benzoic acid as PhCO<sub>2</sub>H where Ph = --C<sub>6</sub>H<sub>5</sub>, the balanced equilibrium equation for the ionization reaction and the equilibrium equation can be written as follows:

$$\begin{array}{r}
\left. \text{PhCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{PhCO}_{2}{}^{-}\text{(aq)} \right. \\
{K_{\text{a}} = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{PhCO}_{2}{}^{-}\rbrack}{\lbrack\text{PhCO}_{2}\text{H}\rbrack}}
\end{array}$$

From the p*K*<sub>a</sub>, we have *K*<sub>a</sub> = 10<sup>−4.20</sup> = 6.3 × 10<sup>−5</sup>.

1.  **B** For the more concentrated solution, we set up our table of initial concentrations, changes in concentrations, and final concentrations:

    ````````{list-table}
    :header-rows: 2

    - - $\left. \text{PhCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{PhCO}_{2}{}^{-}\text{(aq)} \right.$
      - $\left. \text{PhCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{PhCO}_{2}{}^{-}\text{(aq)} \right.$
      - $\left. \text{PhCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{PhCO}_{2}{}^{-}\text{(aq)} \right.$
      - $\left. \text{PhCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{PhCO}_{2}{}^{-}\text{(aq)} \right.$
    - -  
      - \[PhCO<sub>2</sub>H\]
      - \[H<sup>+</sup>\]
      - \[PhCO<sub>2</sub><sup>−</sup>\]
    - - initial
      - 0.0500
      - 1.00 × 10<sup>−7</sup>
      - 0
    - - change
      - −*x*
      - \+*x*
      - \+*x*
    - - final
      - (0.0500 − *x*)
      - (1.00 × 10<sup>−7</sup> + *x*)
      - *x*

    ````````

    Inserting the expressions for the final concentrations into the equilibrium equation and making our usual assumptions, that \[PhCO<sub>2</sub><sup>−</sup>\] and \[H<sup>+</sup>\] are negligible due to the autoionization of water,

    $$\begin{array}{rclc}
    K_{\text{a}} & {= \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{PhCO}_{2}{}^{-}\rbrack}{\lbrack\text{PhCO}_{2}\text{H}\rbrack}} & {= \frac{(x)(x)}{0.0500 - x}} & {= \frac{x^{2}}{0.0500} = 6.3 \times 10^{- 5}} \\
     & {1.8 \times 10^{- 3}} & {= x} & 
    \end{array}$$

    This value is less than 5% of 0.0500, so our simplifying assumption is justified, and \[PhCO<sub>2</sub><sup>−</sup>\] at equilibrium is 1.8 × 10<sup>−3</sup> M. We reach the same conclusion using *C*<sub>HA</sub>: *K*<sub>a</sub>*C*<sub>HA</sub> = (6.3 × 10<sup>−5</sup>)(0.0500) = 3.2 × 10<sup>−6</sup> \> 1.0 × 10<sup>−6</sup>.

    **C** The percent ionized is the ratio of the concentration of PhCO<sub>2</sub><sup>−</sup> to the analytical concentration, multiplied by 100:

    $$\text{percent~ionized} = \frac{\lbrack\text{PhCO}_{2}{}^{-}\rbrack}{C_{\text{PhCO}_{2}\text{H}}} \times 100 = \frac{1.8 \times 10^{- 3}}{0.0500} \times 100 = 3.6\%$$

    Because only 3.6% of the benzoic acid molecules are ionized in a 0.0500 M solution, our simplifying assumptions are confirmed.

2.  **B** For the more dilute solution, we proceed in exactly the same manner. Our table of concentrations is therefore as follows:

    ````````{list-table}
    :header-rows: 2

    - - $\left. \text{PhCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{PhCO}_{2}{}^{-}\text{(aq)} \right.$
      - $\left. \text{PhCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{PhCO}_{2}{}^{-}\text{(aq)} \right.$
      - $\left. \text{PhCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{PhCO}_{2}{}^{-}\text{(aq)} \right.$
      - $\left. \text{PhCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{PhCO}_{2}{}^{-}\text{(aq)} \right.$
    - -  
      - \[PhCO<sub>2</sub>H\]
      - \[H<sup>+</sup>\]
      - \[PhCO<sub>2</sub><sup>−</sup>\]
    - - initial
      - 0.00500
      - 1.00 × 10<sup>−7</sup>
      - 0
    - - change
      - −*x*
      - \+*x*
      - \+*x*
    - - final
      - (0.00500 − *x*)
      - (1.00 × 10<sup>−7</sup> + *x*)
      - *x*

    ````````

    Inserting the expressions for the final concentrations into the equilibrium equation and making our usual simplifying assumptions,

    $$\begin{array}{rclc}
    K_{\text{a}} & {= \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{PhCO}_{2}{}^{-}\rbrack}{\lbrack\text{PhCO}_{2}\text{H}\rbrack}} & {= \frac{(x)(x)}{0.00500 - x}} & {= \frac{x^{2}}{0.00500} = 6.3 \times 10^{- 5}} \\
     & {5.6 \times 10^{- 4}} & {= x} & 
    \end{array}$$

    Unfortunately, this number is greater than 10% of 0.00500, so our assumption that the fraction of benzoic acid that is ionized in this solution could be neglected and that (0.00500 − *x*) ≈ *x* is not valid. Furthermore, we see that *K*<sub>a</sub>*C*<sub>HA</sub> = (6.3 × 10<sup>−5</sup>)(0.00500) = 3.2 × 10<sup>−7</sup> \< 1.0 × 10<sup>−6</sup>. Thus the relevant equation is as follows:

    $$\frac{x^{2}}{0.00500 - x} = 6.3 \times 10^{- 5}$$

    which must be solved using the quadratic formula. Multiplying out the quantities,

    *x*<sup>2</sup> = (6.3 × 10<sup>−5</sup>)(0.00500 − *x*) = (3.2 × 10<sup>−7</sup>) − (6.3 × 10<sup>−5</sup>)*x*

    Rearranging the equation to fit the standard quadratic equation format,

    *x*<sup>2</sup> + (6.3 × 10<sup>−5</sup>)*x* − (3.2 × 10<sup>−7</sup>) = 0

    This equation can be solved by using the quadratic formula:

    $$\begin{aligned}
    x & {= \frac{- b \pm \sqrt{b^{2} - 4ac}}{2a}} \\
     & {= \frac{- (6.3 \times 10^{- 5}) \pm \sqrt{{(6.3 \times 10^{- 5})}^{2} - 4(1)( - 3.2 \times 10^{- 7})}}{2(1)}} \\
     & {= \frac{- (6.3 \times 10^{- 5}) \pm (1.1 \times 10^{- 3})}{2} = 5.3 \times 10^{- 4}\text{~or} - 5.9 \times 10^{- 4}}
    \end{aligned}$$

    Because a negative *x* value corresponds to a negative \[PhCO<sub>2</sub><sup>−</sup>\], which is not physically meaningful, we use the positive solution: *x* = 5.3 × 10<sup>−4</sup>. Thus \[PhCO<sub>2</sub><sup>−</sup>\] = 5.3 × 10<sup>−4</sup> M.

    **C** The percent ionized is therefore

    $$\text{percent~ionized} = \frac{\lbrack\text{PhCO}_{2}{}^{-}\rbrack}{C_{\text{PhCO}_{2}\text{H}}} \times 100 = \frac{5.3 \times 10^{- 4}}{0.00500} \times 100 = 11\%$$

    In the more dilute solution (*C* = 0.00500 M), 11% of the benzoic acid molecules are ionized versus only 3.6% in the more concentrated solution (*C* = 0.0500 M). Decreasing the analytical concentration by a factor of 10 results in an approximately threefold increase in the percentage of benzoic acid molecules that are ionized.

Exercise

Lactic acid (CH<sub>3</sub>CH(OH)CO<sub>2</sub>H) is a weak acid with a p*K*<sub>a</sub> of 3.86 at 25°C. What percentage of the lactic acid is ionized in each solution?

![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/389fd587cf774e1c2c575cdcd6fec516.avif)

1.  a 0.10 M solution
2.  a 0.0020 M solution

**Answer:**

1.  3.7%
2.  23%

### Determining *K*<sub>eq</sub> from *K*<sub>a</sub> and *K*<sub>b</sub>

In [Section 16.2 \"A Qualitative Description of Acid--Base Equilibriums\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02), you learned how to use *K*<sub>a</sub> and *K*<sub>b</sub> values to qualitatively predict whether reactants or products are favored in an acid--base reaction. Tabulated values of *K*<sub>a</sub> (or p*K*<sub>a</sub>) and *K*<sub>b</sub> (or p*K*<sub>b</sub>), plus the *K*<sub>w</sub>, enable us to quantitatively determine the direction and extent of reaction for a weak acid and a weak base by calculating *K* for the reaction. To illustrate how to do this, we begin by writing the dissociation equilibriums for a weak acid and a weak base and then summing them:

(src-averill-1-0-ch16-s04-s03-eq01)=

Equation 16.48

$$\begin{array}{rll}
\text{acid} & \left. \text{HA}\rightleftharpoons\text{H}^{+} + \text{A}^{-} \right. & K_{\text{a}} \\
\text{base} & \left. \text{B~} + \text{~H}_{2}\text{O}\rightleftharpoons\text{HB}^{+} + \text{OH}^{-} \right. & K_{\text{b}} \\
\text{sum} & \left. \text{HA~} + \text{~B} + \text{~H}_{2}\text{O}\rightleftharpoons\text{H}^{+} + \text{A}^{-} + \text{HB}^{+} + \text{OH}^{-} \right. & {K_{\text{sum}} = K_{\text{a}}K_{\text{b}}}
\end{array}$$

The overall reaction has H<sub>2</sub>O on the left and H<sup>+</sup> and OH<sup>−</sup> on the right, which means it involves the autoionization of water $\left. (\text{H}_{2}\text{O}\rightleftharpoons\text{H}^{+} + \text{OH}^{-}) \right.$ in addition to the acid--base equilibrium in which we are interested. We can obtain an equation that includes only the acid--base equilibrium by simply adding the equation for the reverse of the autoionization of water $\left. (\text{H}^{+} + \text{OH}^{-}\rightleftharpoons\text{H}_{2}\text{O}) \right.$, for which *K* = 1/*K*<sub>w</sub>, to the overall equilibrium in [Equation 16.48](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s03-eq01) and canceling:

(src-averill-1-0-ch16-s04-s03-eq02)=

Equation 16.49

$$\begin{array}{ll}
\left. \text{HA~} + \text{~B} + \ \cancel{\text{H}_{2}\text{O}}\rightleftharpoons\cancel{\text{H}^{+}} + \text{A}^{-} + \text{HB}^{+} + \cancel{\text{OH}^{-}} \right. & {K_{\text{sum}} = K_{\text{a}}K_{\text{b}}} \\
\left. \cancel{\text{H}}^{+} + \cancel{\text{OH}^{-}}\rightleftharpoons\cancel{\text{H}_{2}\text{O}} \right. & {1\text{/}K_{\text{w}}} \\
\left. \text{HA~} + \text{~B}\rightleftharpoons\text{A}^{-} + \text{HB}^{+} \right. & {K = (K_{\text{a}}K_{\text{b}})\text{/}K_{\text{w}}}
\end{array}$$

Thus the equilibrium constant for the reaction of a weak acid with a weak base is the product of the ionization constants of the acid and the base divided by *K*<sub>w</sub>. Example 10 illustrates how to calculate the equilibrium constant for the reaction of a weak acid with a weak base.

### Example 10

Fish tend to spoil rapidly, even when refrigerated. The cause of the resulting "fishy" odor is a mixture of amines, particularly methylamine (CH<sub>3</sub>NH<sub>2</sub>), a volatile weak base (p*K*<sub>b</sub> = 3.34). Fish is often served with a wedge of lemon because lemon juice contains citric acid, a triprotic acid with p*K*<sub>a</sub> values of 3.13, 4.76, and 6.40 that can neutralize amines. Calculate the equilibrium constant for the reaction of excess citric acid with methylamine, assuming that only the first dissociation constant of citric acid is important.

![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/90173984c92ca77c4e66e15ee997df00.avif)

**Given:** p*K*<sub>b</sub> for base and p*K*<sub>a</sub> for acid

**Asked for:** *K*

**Strategy:**

**A** Write the balanced equilibrium equation and the equilibrium constant expression for the reaction.

**B** Convert p*K*<sub>a</sub> and p*K*<sub>b</sub> to *K*<sub>a</sub> and *K*<sub>b</sub> and then use [Equation 16.49](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s03-eq02) to calculate *K*.

**Solution:**

**A** If we abbreviate citric acid as H<sub>3</sub>citrate, the equilibrium equation for its reaction with methylamine is as follows:

$$\left. \text{CH}_{3}\text{NH}_{2}\text{(aq)} + \text{H}_{3}\text{citrate(aq)}\rightleftharpoons\text{CH}_{3}\text{NH}_{3}{}^{+}\text{(aq)} + \text{H}_{2}\text{citrate}^{-}\text{(aq)} \right.$$

The equilibrium constant expression for this reaction is as follows:

$$K = \frac{\lbrack\text{CH}_{3}\text{NH}_{3}{}^{+}\rbrack\lbrack\text{H}_{2}\text{citrate}^{-}\rbrack}{\lbrack\text{CH}_{3}\text{NH}_{2}\rbrack\lbrack\text{H}_{3}\text{citrate}\rbrack}$$

**B** [Equation 16.49](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s03-eq02) is *K* = (*K*<sub>a</sub>*K*<sub>b</sub>)/*K*<sub>w</sub>. Converting p*K*<sub>a</sub> and p*K*<sub>b</sub> to *K*<sub>a</sub> and *K*<sub>b</sub> gives *K*<sub>a</sub> = 10<sup>−3.13</sup> = 7.4 × 10<sup>−4</sup> for citric acid and *K*<sub>b</sub> = 10<sup>−3.34</sup> = 4.6 × 10<sup>−4</sup> for methylamine. Substituting these values into the equilibrium equation,

$$K = \frac{K_{\text{a}}K_{\text{b}}}{K_{\text{w}}} = \frac{(7.4 \times 10^{- 4})(4.6 \times 10^{- 4})}{1.01 \times 10^{- 14}} = 3.4 \times 10^{7}$$

The value of p*K* can also be calculated directly by taking the negative logarithm of both sides of [Equation 16.49](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s03-eq02), which gives

p*K* = p*K*<sub>a</sub> + p*K*<sub>b</sub> − p*K*<sub>w</sub> = 3.13 + 3.34 − 14.00 = −7.53

Thus *K* = 10<sup>−(−7.53)</sup> = 3.4 × 10<sup>7</sup>, in agreement with the earlier value. In either case, the *K* values show that the reaction of citric acid with the volatile, foul-smelling methylamine lies very far to the right, favoring the formation of a much less volatile salt with no odor. This is one reason a little lemon juice helps make less-than-fresh fish more appetizing.

Exercise

Dilute aqueous ammonia solution, often used as a cleaning agent, is also effective as a deodorizing agent. To see why, calculate the equilibrium constant for the reaction of aqueous ammonia with butyric acid (CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CO<sub>2</sub>H), a particularly foul-smelling substance associated with the odor of rancid butter and smelly socks. The p*K*<sub>b</sub> of ammonia is 4.75, and the p*K*<sub>a</sub> of butyric acid is 4.83.

**Answer:** 2.6 × 10<sup>4</sup>

````````````{important} Summary

If the concentration of one or more of the species in a solution of an acid or a base is determined experimentally, *K*<sub>a</sub> and *K*<sub>b</sub> can be calculated, and *K*<sub>a</sub>, p*K*<sub>a</sub>, *K*<sub>b</sub>, and p*K*<sub>b</sub> can be used to quantitatively describe the composition of solutions of acids and bases. The concentrations of all species present in solution can be determined, as can the pH of the solution and the percentage of the acid or base that is ionized. The equilibrium constant for the reaction of a weak acid with a weak base can be calculated from *K*<sub>a</sub> (or p*K*<sub>a</sub>), *K*<sub>b</sub> (or p*K*<sub>b</sub>), and *K*<sub>w</sub>.

````````````

````````````{important} Key Takeaway

- For a solution of a weak acid or a weak base, the percent ionization increases as the *K*<sub>a</sub> or the *K*<sub>b</sub> increases and as the analytical concentration decreases.

````````````

````````````{important} Key Equations

**Percent ionization of acid**

[Equation 16.41](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s02-eq01): $\frac{\lbrack\text{H}^{+}\rbrack}{C_{\text{HA}}} \times 100$

**Percent ionization of base**

[Equation 16.42](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s02-eq02): $\frac{\lbrack\text{OH}^{-}\rbrack}{C_{\text{B}}} \times 100$

**Equilibrium constant for reaction of a weak acid with a weak base**

[Equation 16.49](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s03-eq02): $K = \frac{K_{\text{a}}K_{\text{b}}}{K_{\text{w}}}$

````````````

### Conceptual Problems

1.  Explain why the analytical concentration (*C*) of H<sub>2</sub>SO<sub>4</sub> is equal to \[H<sub>2</sub>SO<sub>4</sub>\] + \[HSO<sub>4</sub><sup>−</sup>\] + \[SO<sub>4</sub><sup>2−</sup>\].

2.  Write an expression for the analytical concentration (*C*) of H<sub>3</sub>PO<sub>4</sub> in terms of the concentrations of the species actually present in solution.

3.  For relatively dilute solutions of a weak acid such as acetic acid (CH<sub>3</sub>CO<sub>2</sub>H), the concentration of undissociated acetic acid in solution is often assumed to be the same as the analytical concentration. Explain why this is a valid practice.

4.  How does dilution affect the percent ionization of a weak acid or a weak base?

5.  What is the relationship between the *K*<sub>a</sub> of a weak acid and its percent ionization? Does a compound with a large p*K*<sub>a</sub> value have a higher or a lower percent ionization than a compound with a small p*K*<sub>a</sub> value (assuming the same analytical concentration in both cases)? Explain.

6.  For a dilute solution of a weak acid (HA), show that the pH of the solution can be approximated using the following equation (where *C*<sub>HA</sub> is the analytical concentration of the weak acid):

    $$\text{pH} = - \log\sqrt{K_{\text{a}} \cdot C_{\text{HA}}}$$

    Under what conditions is this approximation valid?

### Numerical Problems

1.  The p*K*<sub>a</sub> of NH<sub>3</sub> is estimated to be 35. Its conjugate base, the amide ion (NH<sub>2</sub><sup>−</sup>), can be isolated as an alkali metal salt, such as sodium amide (NaNH<sub>2</sub>). Calculate the pH of a solution prepared by adding 0.100 mol of sodium amide to 1.00 L of water. Does the pH differ appreciably from the pH of a NaOH solution of the same concentration? Why or why not?

2.  Phenol is a topical anesthetic that has been used in throat lozenges to relieve sore throat pain. Describe in detail how you would prepare a 2.00 M solution of phenol (C<sub>6</sub>H<sub>5</sub>OH) in water; then write equations to show all the species present in the solution. What is the equilibrium constant expression for the reaction of phenol with water? Use the information in [Chapter 27 \"Appendix C: Dissociation Constants and p\"](/appendices/appendix-c-dissociation-consta.md#src-averill-1-0-ch96appc) to calculate the pH of the phenol solution.

3.  Describe in detail how you would prepare a 1.50 M solution of methylamine in water; then write equations to show all the species present in the solution. What is the equilibrium constant expression for the reaction of methylamine with water? Use the information in [Table 16.3 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t02) to calculate the pH of the solution.

4.  A 0.200 M solution of diethylamine, a substance used in insecticides and fungicides, is only 3.9% ionized at 25°C. Write an equation showing the equilibrium reaction and then calculate the p*K*<sub>b</sub> of diethylamine. What is the p*K*<sub>a</sub> of its conjugate acid, the diethylammonium ion? What is the equilibrium constant expression for the reaction of diethylammonium chloride with water?

5.  A 1.00 M solution of fluoroacetic acid (FCH<sub>2</sub>CO<sub>2</sub>H) is 5% dissociated in water. What is the equilibrium constant expression for the dissociation reaction? Calculate the concentration of each species in solution and then calculate the p*K*<sub>a</sub> of FCH<sub>2</sub>CO<sub>2</sub>H.

6.  The p*K*<sub>a</sub> of 3-chlorobutanoic acid (CH<sub>3</sub>CHClCH<sub>2</sub>CO<sub>2</sub>H) is 4.05. What percentage is dissociated in a 1.0 M solution? Do you expect the p*K*<sub>a</sub> of butanoic acid to be greater than or less than the p*K*<sub>a</sub> of 3-chlorobutanoic acid? Why?

7.  The p*K*<sub>a</sub> of the ethylammonium ion (C<sub>2</sub>H<sub>5</sub>NH<sub>3</sub><sup>+</sup>) is 10.64. What percentage of ethylamine is ionized in a 1.00 M solution of ethylamine?

8.  The p*K*<sub>a</sub> of Cl<sub>3</sub>CCO<sub>2</sub>H is 0.64. What is the pH of a 0.580 M solution? What percentage of the Cl<sub>3</sub>CCO<sub>2</sub>H is dissociated?

9.  The pH of a 0.150 M solution of aniline hydrochloride (C<sub>6</sub>H<sub>5</sub>NH<sub>3</sub><sup>+</sup>Cl<sup>−</sup>) is 2.70. What is the p*K*<sub>b</sub> of the conjugate base, aniline (C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub>)? Do you expect the p*K*<sub>b</sub> of (CH<sub>3</sub>)<sub>2</sub>CHNH<sub>2</sub> to be greater than or less than the p*K*<sub>b</sub> of C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub>? Why?

10. What is the pH of a 0.620 M solution of CH<sub>3</sub>NH<sub>3</sub><sup>+</sup>Br<sup>−</sup> if the p*K*<sub>b</sub> of CH<sub>3</sub>NH<sub>2</sub> is 10.62?

11. The p*K*<sub>b</sub> of 4-hydroxypyridine is 10.80 at 25°C. What is the pH of a 0.0250 M solution?

    ![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/fc34cd0dbfb2bc06c912d6619481811d.avif)

12. The p*K*<sub>a</sub> values of formic acid and the methylammonium ion are 3.75 and 10.62, respectively. Calculate *K* for the following reaction:

    $$\left. \text{HCO}_{2}{}^{-}\text{(aq)} + \text{CH}_{3}\text{NH}_{3}{}^{+}\text{(aq)}\rightleftharpoons\text{HCO}_{2}\text{H(aq)} + \text{CH}_{3}\text{NH}_{2}\text{(aq)} \right.$$

13. The p*K*<sub>a</sub> values of butanoic acid and the ammonium ion are 4.82 and 9.24, respectively. Calculate *K* for the following reaction:

    $$\left. \text{CH}_{3}\text{CH}_{2}\text{CH}_{2}\text{CO}_{2}{}^{-}\text{(aq)} + \text{NH}_{4}{}^{+}\text{(aq)}\rightleftharpoons\text{CH}_{3}\text{CH}_{2}\text{CH}_{2}\text{CO}_{2}\text{H(aq)} + \text{NH}_{3}\text{(aq)} \right.$$

14. Use the information in [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01) to calculate the pH of a 0.0968 M solution of calcium formate.

15. Calculate the pH of a 0.24 M solution of sodium lactate. The p*K*<sub>a</sub> of lactic acid is 3.86.

16. Use the information in [Table 16.3 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t02) to determine the pH of a solution prepared by dissolving 750.0 mg of methylammonium chloride (CH<sub>3</sub>NH<sub>3</sub><sup>+</sup>Cl<sup>−</sup>) in enough water to make 150.0 mL of solution.

17. Use the information in [Table 16.2 \"Values of \"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-t01) to determine the pH of a solution prepared by dissolving 855 mg of sodium nitrite (NaNO<sub>2</sub>) in enough water to make 100.0 mL of solution.

### Answers

1.  

2.  

3.  

4.  

5.  

6.  

7.  

8.  

9.  p*K*<sub>b</sub> = 9.43; (CH<sub>3</sub>)<sub>2</sub>CHNH<sub>2</sub> will be a stronger base and have a lower p*K*<sub>b</sub>; aniline is a weaker base because the lone pair on the nitrogen atom can be delocalized on the aromatic ring.

10. 

11. 

12. 

13. 3.8 × 10<sup>−5</sup>

14. 

15. 

16. 

17. 8.18

(src-averill-1-0-ch16-s05)=

## 16.5 Acid--Base Titrations

````````````{note} Learning Objective

1.  To calculate the pH at any point in an acid--base titration.

````````````

In [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04), you learned that in an acid--base titration, a buret is used to deliver measured volumes of an acid or a base solution of known concentration (the *titrant*) to a flask that contains a solution of a base or an acid, respectively, of unknown concentration (the *unknown*). If the concentration of the titrant is known, then the concentration of the unknown can be determined. The following discussion focuses on the pH changes that occur during an acid--base titration. Plotting the pH of the solution in the flask against the amount of acid or base added produces a titration curve[^chem-10]. The shape of the curve provides important information about what is occurring in solution during the titration.

### Titrations of Strong Acids and Bases

Part (a) of [Figure 16.17 \"Solution pH as a Function of the Volume of a Strong Acid or a Strong Base Added to Distilled Water\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s01-f01) shows a plot of the pH as 0.20 M HCl is gradually added to 50.00 mL of pure water. The pH of the sample in the flask is initially 7.00 (as expected for pure water), but it drops very rapidly as HCl is added. Eventually the pH becomes constant at 0.70---a point well beyond its value of 1.00 with the addition of 50.0 mL of HCl (0.70 is the pH of 0.20 M HCl). In contrast, when 0.20 M NaOH is added to 50.00 mL of distilled water, the pH (initially 7.00) climbs very rapidly at first but then more gradually, eventually approaching a limit of 13.30 (the pH of 0.20 M NaOH), again well beyond its value of 13.00 with the addition of 50.0 mL of NaOH as shown in part (b) in [Figure 16.17 \"Solution pH as a Function of the Volume of a Strong Acid or a Strong Base Added to Distilled Water\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s01-f01). As you can see from these plots, the titration curve for adding a base is the mirror image of the curve for adding an acid.

(src-averill-1-0-ch16-s05-s01-f01)=

Figure 16.17 Solution pH as a Function of the Volume of a Strong Acid or a Strong Base Added to Distilled Water

![Figure 16.17 Solution pH as a Function of the Volume of a Strong Acid or a Strong Base Added to Distilled Water](/images/section_20/a2f00fda11d1d9b987fef32370b9c3c0.avif)

\(a\) When 0.20 M HCl is added to 50.0 mL of distilled water, the pH rapidly decreases until it reaches a minimum at the pH of 0.20 M HCl. (b) Conversely, when 0.20 M NaOH is added to 50.0 mL of distilled water, the pH rapidly increases until it reaches a maximum at the pH of 0.20 M NaOH.

Suppose that we now add 0.20 M NaOH to 50.0 mL of a 0.10 M solution of HCl. Because HCl is a strong acid that is completely ionized in water, the initial \[H<sup>+</sup>\] is 0.10 M, and the initial pH is 1.00. Adding NaOH decreases the concentration of H<sup>+</sup> because of the neutralization reaction: $\left. (\text{OH}^{-} + \text{H}^{+}\rightleftharpoons\text{H}_{2}\text{O}) \right.$ (in part (a) in [Figure 16.18 \"The Titration of (a) a Strong Acid with a Strong Base and (b) a Strong Base with a Strong Acid\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s01-f02)). Thus the pH of the solution increases gradually. Near the equivalence point[^chem-11], however, the point at which the number of moles of base (or acid) added equals the number of moles of acid (or base) originally present in the solution, the pH increases much more rapidly because most of the H<sup>+</sup> ions originally present have been consumed. (For more information on titrations and the equivalence point, see [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04), [Section 4.9 \"Quantitative Analysis Using Titrations\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04-s09).) For the titration of a monoprotic strong acid (HCl) with a *monobasic* strong base (NaOH), we can calculate the volume of base needed to reach the equivalence point from the following relationship:

Equation 16.50

$$\begin{aligned}
\text{moles~of~base} & {= \text{~moles~of~acid}} \\
{\text{(volume)}_{\text{b}}\text{(molarity)}_{\text{b}}} & {= \text{(volume)}_{\text{a}}\text{(molarity)}_{\text{a}}} \\
{V_{\text{b}}M_{\text{b}}} & {= V_{\text{a}}M_{\text{a}}}
\end{aligned}$$

If 0.20 M NaOH is added to 50.0 mL of a 0.10 M solution of HCl, we solve for *V*<sub>b</sub>:

$$\begin{aligned}
{V_{\text{b}}(0.20\ \cancel{\text{M}})} & {= (0.0500\text{~L})(0.10\cancel{\text{M}})} \\
V_{\text{b}} & {= 0.025\text{~L} = 25\text{~mL}}
\end{aligned}$$

(src-averill-1-0-ch16-s05-s01-f02)=

Figure 16.18 The Titration of (a) a Strong Acid with a Strong Base and (b) a Strong Base with a Strong Acid

![Figure 16.18 The Titration of (a) a Strong Acid with a Strong Base and (b) a Strong Base with a Strong Acid](/images/section_20/dc831803a84042fc55edefa04b1424a5.avif)

\(a\) As 0.20 M NaOH is slowly added to 50.0 mL of 0.10 M HCl, the pH increases slowly at first, then increases very rapidly as the equivalence point is approached, and finally increases slowly once more. (b) Conversely, as 0.20 M HCl is slowly added to 50.0 mL of 0.10 M NaOH, the pH decreases slowly at first, then decreases very rapidly as the equivalence point is approached, and finally decreases slowly once more.

At the equivalence point (when 25.0 mL of NaOH solution has been added), the neutralization is complete: only a salt remains in solution (NaCl), and the pH of the solution is 7.00. Adding more NaOH produces a rapid increase in pH, but eventually the pH levels off at a value of about 13.30, the pH of 0.20 M NaOH.

As shown in part (b) in [Figure 16.18 \"The Titration of (a) a Strong Acid with a Strong Base and (b) a Strong Base with a Strong Acid\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s01-f02), the titration of 50.0 mL of a 0.10 M solution of NaOH with 0.20 M HCl produces a titration curve that is nearly the mirror image of the titration curve in part (a) in [Figure 16.18 \"The Titration of (a) a Strong Acid with a Strong Base and (b) a Strong Base with a Strong Acid\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s01-f02). The pH is initially 13.00, and it slowly decreases as HCl is added. As the equivalence point is approached, the pH drops rapidly before leveling off at a value of about 0.70, the pH of 0.20 M HCl.

The titration of either a strong acid with a strong base or a strong base with a strong acid produces an S-shaped curve. The curve is somewhat asymmetrical because the steady increase in the volume of the solution during the titration causes the solution to become more dilute. Due to the leveling effect, the shape of the curve for a titration involving a strong acid and a strong base depends on *only* the concentrations of the acid and base, *not* their identities.

````````````{important} Note the Pattern

The shape of the titration curve involving a strong acid and a strong base depends only on their concentrations, not their identities.

````````````

### Example 11

Calculate the pH of the solution after 24.90 mL of 0.200 M NaOH has been added to 50.00 mL of 0.100 M HCl.

**Given:** volumes and concentrations of strong base and acid

**Asked for:** pH

**Strategy:**

**A** Calculate the number of millimoles of H<sup>+</sup> and OH<sup>−</sup> to determine which, if either, is in excess after the neutralization reaction has occurred. If one species is in excess, calculate the amount that remains after the neutralization reaction.

**B** Determine the final volume of the solution. Calculate the concentration of the species in excess and convert this value to pH.

**Solution:**

**A** Because 0.100 mol/L is equivalent to 0.100 mmol/mL, the number of millimoles of H<sup>+</sup> in 50.00 mL of 0.100 M HCl can be calculated as follows:

$$50.00\ \cancel{\text{mL}}\left( \frac{0.100\text{~mmol~HCl}}{\cancel{\text{mL}}} \right) = 5.00\text{~mmol~HCl} = 5.00\text{~mmol~H}^{+}$$

The number of millimoles of NaOH added is as follows:

$$24.90\ \cancel{\text{mL}}\left( \frac{0.200\text{~mmol~NaOH}}{\cancel{\text{mL}}} \right) = 4.98\text{~mmol~NaOH} = 4.98\text{~mmol~OH}^{-}$$

Thus H<sup>+</sup> is in excess. To completely neutralize the acid requires the addition of 5.00 mmol of OH<sup>−</sup> to the HCl solution. Because only 4.98 mmol of OH<sup>−</sup> has been added, the amount of excess H<sup>+</sup> is 5.00 mmol − 4.98 mmol = 0.02 mmol of H<sup>+</sup>.

**B** The final volume of the solution is 50.00 mL + 24.90 mL = 74.90 mL, so the final concentration of H<sup>+</sup> is as follows:

$$\lbrack\text{H}^{+}\rbrack = \frac{0.02\text{~mmol~H}^{+}}{74.90\text{~mL}} = 3 \times 10^{- 4}\text{~M}$$

The pH is −log\[H<sup>+</sup>\] = −log(3 × 10<sup>−4</sup>) = 3.5, which is significantly less than the pH of 7.00 for a neutral solution.

Exercise

Calculate the pH of a solution prepared by adding 40.00 mL of 0.237 M HCl to 75.00 mL of a 0.133 M solution of NaOH.

**Answer:** 11.6

### Titrations of Weak Acids and Bases

In contrast to strong acids and bases, the shape of the titration curve for a weak acid or a weak base depends dramatically on the identity of the acid or the base and the corresponding *K*<sub>a</sub> or *K*<sub>b</sub>. As we shall see, the pH also changes much more gradually around the equivalence point in the titration of a weak acid or a weak base. As you learned in [Section 16.4 \"Quantitative Aspects of Acid--Base Equilibriums\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04), \[H<sup>+</sup>\] of a solution of a weak acid (HA) is *not* equal to the concentration of the acid but depends on both its p*K*<sub>a</sub> and its concentration. Because only a fraction of a weak acid dissociates, \[H<sup>+</sup>\] is less than \[HA\]. Thus the pH of a solution of a weak acid is greater than the pH of a solution of a strong acid of the same concentration. Part (a) in [Figure 16.19 \"The Titration of (a) a Weak Acid with a Strong Base and (b) a Weak Base with a Strong Acid\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s02-f01) shows the titration curve for 50.0 mL of a 0.100 M solution of acetic acid with 0.200 M NaOH superimposed on the curve for the titration of 0.100 M HCl shown in part (a) in [Figure 16.18 \"The Titration of (a) a Strong Acid with a Strong Base and (b) a Strong Base with a Strong Acid\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s01-f02). Below the equivalence point, the two curves are very different. Before any base is added, the pH of the acetic acid solution is greater than the pH of the HCl solution, and the pH changes more rapidly during the first part of the titration. Note also that the pH of the acetic acid solution at the equivalence point is greater than 7.00. That is, at the equivalence point, the solution is basic. In addition, the change in pH around the equivalence point is only about half as large as for the HCl titration; the magnitude of the pH change at the equivalence point depends on the p*K*<sub>a</sub> of the acid being titrated. Above the equivalence point, however, the two curves are identical. Once the acid has been neutralized, the pH of the solution is controlled only by the amount of excess NaOH present, regardless of whether the acid is weak or strong.

````````````{important} Note the Pattern

The shape of the titration curve of a weak acid or weak base depends heavily on their identities and the *K*<sub>a</sub> or *K*<sub>b</sub>.

````````````

The titration curve in part (a) in [Figure 16.19 \"The Titration of (a) a Weak Acid with a Strong Base and (b) a Weak Base with a Strong Acid\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s02-f01) was created by calculating the starting pH of the acetic acid solution before any NaOH is added and then calculating the pH of the solution after adding increasing volumes of NaOH. The procedure is illustrated in the following subsection and Example 12 for three points on the titration curve, using the p*K*<sub>a</sub> of acetic acid (4.76 at 25°C; *K*<sub>a</sub> = 1.7 × 10<sup>−5</sup>).

(src-averill-1-0-ch16-s05-s02-f01)=

Figure 16.19 The Titration of (a) a Weak Acid with a Strong Base and (b) a Weak Base with a Strong Acid

![Figure 16.19 The Titration of (a) a Weak Acid with a Strong Base and (b) a Weak Base with a Strong Acid](/images/section_20/f376254891428b8cfb7d8e8ca3fd0060.avif)

\(a\) As 0.200 M NaOH is slowly added to 50.0 mL of 0.100 M acetic acid, the pH increases slowly at first, then increases rapidly as the equivalence point is approached, and then again increases more slowly. The corresponding curve for the titration of 50.0 mL of 0.100 M HCl with 0.200 M NaOH is shown as a dashed line. (b) As 0.200 M HCl is slowly added to 50.0 mL of 0.100 M NH<sub>3</sub>, the pH decreases slowly at first, then decreases rapidly as the equivalence point is approached, and then again decreases more slowly. The corresponding curve for the titration of 50.0 mL of 0.100 M NaOH with 0.200 M HCl is shown as a dashed line.

#### Calculating the pH of a Solution of a Weak Acid or a Weak Base

As explained [Section 16.4 \"Quantitative Aspects of Acid--Base Equilibriums\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04), if we know *K*<sub>a</sub> or *K*<sub>b</sub> and the initial concentration of a weak acid or a weak base, we can calculate the pH of a solution of a weak acid or a weak base by setting up a table of initial concentrations, changes in concentrations, and final concentrations. In this situation, the initial concentration of acetic acid is 0.100 M. If we define *x* as \[H<sup>+</sup>\] due to the dissociation of the acid, then the table of concentrations for the ionization of 0.100 M acetic acid is as follows:

````````{list-table}
:header-rows: 2

- - $\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} \right.$
  - $\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} \right.$
  - $\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} \right.$
  - $\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} \right.$
- -  
  - \[CH<sub>3</sub>CO<sub>2</sub>H\]
  - \[H<sup>+</sup>\]
  - \[CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>\]
- - initial
  - 0.100
  - 1.00 × 10<sup>−7</sup>
  - 0
- - change
  - −*x*
  - \+*x*
  - \+*x*
- - final
  - (0.100 − *x*)
  - *x*
  - *x*

````````

In this and all subsequent examples, we will ignore \[H<sup>+</sup>\] and \[OH<sup>−</sup>\] due to the autoionization of water when calculating the final concentration. However, you should use [Equation 16.45](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s02-eq05) and [Equation 16.46](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04-s02-eq06) to check that this assumption is justified.

Inserting the expressions for the final concentrations into the equilibrium equation (and using approximations),

$$K_{\text{a}} = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{CH}_{3}\text{CO}_{2}{}^{-}\rbrack}{\lbrack\text{CH}_{3}\text{CO}_{2}\text{H}\rbrack} = \frac{(x)(x)}{0.100 - x} \approx \frac{x^{2}}{0.100} = 1.74 \times 10^{- 5}$$

Solving this equation gives *x* = \[H<sup>+</sup>\] = 1.32 × 10<sup>−3</sup> M. Thus the pH of a 0.100 M solution of acetic acid is as follows:

pH = −log(1.32 × 10<sup>−3</sup>) = 2.879

#### Calculating the pH during the Titration of a Weak Acid or a Weak Base

Now consider what happens when we add 5.00 mL of 0.200 M NaOH to 50.00 mL of 0.100 M CH<sub>3</sub>CO<sub>2</sub>H (part (a) in [Figure 16.19 \"The Titration of (a) a Weak Acid with a Strong Base and (b) a Weak Base with a Strong Acid\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s02-f01)). Because the neutralization reaction proceeds to completion, all of the OH<sup>−</sup> ions added will react with the acetic acid to generate acetate ion and water:

Equation 16.51

CH<sub>3</sub>CO<sub>2</sub>H(aq) + OH<sup>−</sup>(aq) → CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>(aq) + H<sub>2</sub>O(l)

All problems of this type must be solved in two steps: a stoichiometric calculation followed by an equilibrium calculation. In the first step, we use the stoichiometry of the neutralization reaction to calculate the *amounts* of acid and conjugate base present in solution after the neutralization reaction has occurred. In the second step, we use the equilibrium equation ([Equation 16.15](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq02)) to determine \[H<sup>+</sup>\] of the resulting solution.

**Step 1:** To determine the amount of acid and conjugate base in solution after the neutralization reaction, we calculate the amount of CH<sub>3</sub>CO<sub>2</sub>H in the original solution and the amount of OH<sup>−</sup> in the NaOH solution that was added. The acetic acid solution contained

$$50.00\ \cancel{\text{mL}}\left( \frac{0.100\text{~mmol~CH}_{3}\text{CO}_{2}\text{H}}{\cancel{\text{mL}}} \right) = 5.00\text{~mmol~CH}_{3}\text{CO}_{2}\text{H}$$

The NaOH solution contained

$$5.00\ \cancel{\text{mL}}\left( \frac{0.200\text{~mmol~NaOH}}{\cancel{\text{mL}}} \right) = 1.00\text{~mmol~NaOH}$$

Comparing the amounts shows that CH<sub>3</sub>CO<sub>2</sub>H is in excess. Because OH<sup>−</sup> reacts with CH<sub>3</sub>CO<sub>2</sub>H in a 1:1 stoichiometry, the amount of excess CH<sub>3</sub>CO<sub>2</sub>H is as follows:

5.00 mmol CH<sub>3</sub>CO<sub>2</sub>H − 1.00 mmol OH<sup>−</sup> = 4.00 mmol CH<sub>3</sub>CO<sub>2</sub>H

Each 1 mmol of OH<sup>−</sup> reacts to produce 1 mmol of acetate ion, so the final amount of CH<sub>3</sub>CO<sub>2</sub><sup>−</sup> is 1.00 mmol.

The stoichiometry of the reaction is summarized in the following table, which shows the numbers of moles of the various species, *not* their concentrations.

````````{list-table}
:header-rows: 2

- - $\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)} + \text{OH}^{-}\text{(aq)}\rightarrow\text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)} \right.$
  - $\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)} + \text{OH}^{-}\text{(aq)}\rightarrow\text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)} \right.$
  - $\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)} + \text{OH}^{-}\text{(aq)}\rightarrow\text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)} \right.$
  - $\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)} + \text{OH}^{-}\text{(aq)}\rightarrow\text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)} \right.$
- -  
  - \[CH<sub>3</sub>CO<sub>2</sub>H\]
  - \[OH<sup>−</sup>\]
  - \[CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>\]
- - initial
  - 5.00 mmol
  - 1.00 mmol
  - 0 mmol
- - change
  - −1.00 mmol
  - −1.00 mmol
  - +1.00 mmol
- - final
  - 4.00 mmol
  - 0 mmol
  - 1.00 mmol

````````

This table gives the initial amount of acetate and the final amount of OH<sup>−</sup> ions as 0. Because an aqueous solution of acetic acid always contains at least a small amount of acetate ion in equilibrium with acetic acid, however, the initial acetate concentration is not actually 0. The value can be ignored in this calculation because the amount of CH<sub>3</sub>CO<sub>2</sub><sup>−</sup> in equilibrium is insignificant compared to the amount of OH<sup>−</sup> added. Moreover, due to the autoionization of water, no aqueous solution can contain 0 mmol of OH<sup>−</sup>, but the amount of OH<sup>−</sup> due to the autoionization of water is insignificant compared to the amount of OH<sup>−</sup> added. We use the initial amounts of the reactants to determine the stoichiometry of the reaction and defer a consideration of the equilibrium until the second half of the problem.

**Step 2:** To calculate \[H<sup>+</sup>\] at equilibrium following the addition of NaOH, we must first calculate \[CH<sub>3</sub>CO<sub>2</sub>H\] and \[CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>\] using the number of millimoles of each and the total volume of the solution at this point in the titration:

$$\begin{aligned}
\text{final~volume} & {= 50.00\text{~mL} + 5.00\text{~mL} = 55.00\text{~mL}} \\
{\lbrack\text{CH}_{3}\text{CO}_{2}\text{H}\rbrack} & {= \frac{4.00\text{~mmol~CH}_{3}\text{CO}_{2}\text{H}}{55.00\text{~mL}} = 7.27 \times 10^{- 2}\text{~M}} \\
{\lbrack\text{CH}_{3}\text{CO}_{2}{}^{-}\rbrack} & {= \frac{1.00\text{~mmol~CH}_{3}\text{CO}_{2}{}^{-}}{55.00\text{~mL}} = 1.82 \times 10^{- 2}\text{~M}}
\end{aligned}$$

Knowing the concentrations of acetic acid and acetate ion at equilibrium and *K*<sub>a</sub> for acetic acid (1.74 × 10<sup>−5</sup>), we can use [Equation 16.15](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq02) to calculate \[H<sup>+</sup>\] at equilibrium:

$$K_{\text{a}} = \frac{\lbrack\text{CH}_{3}\text{CO}_{2}{}^{-}\rbrack\lbrack\text{H}^{+}\rbrack}{\lbrack\text{CH}_{3}\text{CO}_{2}\text{H}\rbrack}$$

$$\lbrack\text{H}^{+}\rbrack = \frac{K_{\text{a}}\lbrack\text{CH}_{3}\text{CO}_{2}\text{H}\rbrack}{\lbrack\text{CH}_{3}\text{CO}_{2}{}^{-}\rbrack} = \frac{(1.74 \times 10^{- 5})(7.27 \times 10^{- 2}\text{~M})}{1.82 \times 10^{- 2}} = 6.95 \times 10^{- 5}\text{~M}$$

Calculating −log\[H<sup>+</sup>\] gives pH = −log(6.95 × 10<sup>−5</sup>) = 4.158.

Comparing the titration curves for HCl and acetic acid in part (a) in [Figure 16.19 \"The Titration of (a) a Weak Acid with a Strong Base and (b) a Weak Base with a Strong Acid\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s02-f01), we see that adding the same amount (5.00 mL) of 0.200 M NaOH to 50 mL of a 0.100 M solution of both acids causes a much smaller pH change for HCl (from 1.00 to 1.14) than for acetic acid (2.88 to 4.16). This is consistent with the qualitative description of the shapes of the titration curves at the beginning of this section. In Example 12, we calculate another point for constructing the titration curve of acetic acid.

### Example 12

What is the pH of the solution after 25.00 mL of 0.200 M NaOH is added to 50.00 mL of 0.100 M acetic acid?

**Given:** volume and molarity of base and acid

**Asked for:** pH

**Strategy:**

**A** Write the balanced chemical equation for the reaction. Then calculate the initial numbers of millimoles of OH<sup>−</sup> and CH<sub>3</sub>CO<sub>2</sub>H. Determine which species, if either, is present in excess.

**B** Tabulate the results showing initial numbers, changes, and final numbers of millimoles.

**C** If excess acetate is present after the reaction with OH<sup>−</sup>, write the equation for the reaction of acetate with water. Use a tabular format to obtain the concentrations of all the species present.

**D** Calculate *K*<sub>b</sub> using the relationship *K*<sub>w</sub> = *K*<sub>a</sub>*K*<sub>b</sub> ([Equation 16.23](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq10)). Calculate \[OH<sup>−</sup>\] and use this to calculate the pH of the solution.

**Solution:**

**A** Ignoring the spectator ion (Na<sup>+</sup>), the equation for this reaction is as follows:

CH<sub>3</sub>CO<sub>2</sub>H(aq) + OH<sup>−</sup>(aq) → CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>(aq) + H<sub>2</sub>O(l)

The initial numbers of millimoles of OH<sup>−</sup> and CH<sub>3</sub>CO<sub>2</sub>H are as follows:

$$25.00\ \cancel{\text{mL}}\left( \frac{0.200\text{~mmol~OH}^{-}}{\cancel{\text{mL}}} \right) = 5.00\text{~mmol~OH}^{-}$$

$$50.00\ \cancel{\text{mL}}\left( \frac{0.100\text{~CH}_{3}\text{CO}_{2}\text{H}}{\cancel{\text{mL}}} \right) = 5.00\text{~mmol~CH}_{3}\text{CO}_{2}\text{H}$$

The number of millimoles of OH<sup>−</sup> equals the number of millimoles of CH<sub>3</sub>CO<sub>2</sub>H, so neither species is present in excess.

**B** Because the number of millimoles of OH<sup>−</sup> added corresponds to the number of millimoles of acetic acid in solution, this is the equivalence point. The results of the neutralization reaction can be summarized in tabular form.

````````{list-table}
:header-rows: 2

- - $\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)} + \text{OH}^{-}\text{(aq)}\rightarrow\text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)} \right.$
  - $\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)} + \text{OH}^{-}\text{(aq)}\rightarrow\text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)} \right.$
  - $\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)} + \text{OH}^{-}\text{(aq)}\rightarrow\text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)} \right.$
  - $\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)} + \text{OH}^{-}\text{(aq)}\rightarrow\text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)} \right.$
- -  
  - \[CH<sub>3</sub>CO<sub>2</sub>H\]
  - \[OH<sup>−</sup>\]
  - \[CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>\]
- - initial
  - 5.00 mmol
  - 5.00 mmol
  - 0 mmol
- - change
  - −5.00 mmol
  - −5.00 mmol
  - +5.00 mmol
- - final
  - 0 mmol
  - 0 mmol
  - 5.00 mmol

````````

**C** Because the product of the neutralization reaction is a weak base, we must consider the reaction of the weak base *with water* to calculate \[H<sup>+</sup>\] at equilibrium and thus the final pH of the solution. The initial concentration of acetate is obtained from the neutralization reaction:

$$\lbrack\text{CH}_{3}\text{CO}_{2}\rbrack = \frac{5.00\text{~mmol~CH}_{3}\text{CO}_{2}}{(50.00 + 25.00)\text{~mL}} = 6.67 \times 10^{- 2}\text{~M}$$

The equilibrium reaction of acetate with water is as follows:

$$\left. \text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{CH}_{3}\text{CO}_{2}\text{H(aq)} + \text{OH}^{-}\text{(aq)} \right.$$

The equilibrium constant for this reaction is *K*<sub>b</sub> = *K*<sub>w</sub>/*K*<sub>a</sub>, where *K*<sub>a</sub> is the acid ionization constant of acetic acid. We therefore define *x* as \[OH<sup>−</sup>\] produced by the reaction of acetate with water. Here is the completed table of concentrations:

````````{list-table}
:header-rows: 2

- - $\left. \text{H}_{2}\text{O(l)} + \text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)}\rightleftharpoons\text{CH}_{3}\text{CO}_{2}\text{H(aq)} + \text{OH}^{-}\text{(aq)}{} \right.$
  - $\left. \text{H}_{2}\text{O(l)} + \text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)}\rightleftharpoons\text{CH}_{3}\text{CO}_{2}\text{H(aq)} + \text{OH}^{-}\text{(aq)}{} \right.$
  - $\left. \text{H}_{2}\text{O(l)} + \text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)}\rightleftharpoons\text{CH}_{3}\text{CO}_{2}\text{H(aq)} + \text{OH}^{-}\text{(aq)}{} \right.$
  - $\left. \text{H}_{2}\text{O(l)} + \text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)}\rightleftharpoons\text{CH}_{3}\text{CO}_{2}\text{H(aq)} + \text{OH}^{-}\text{(aq)}{} \right.$
- -  
  - \[CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>\]
  - \[CH<sub>3</sub>CO<sub>2</sub>H\]
  - \[OH<sup>−</sup>\]
- - initial
  - 0.0667
  - 0
  - 1.00 × 10<sup>−7</sup>
- - change
  - −*x*
  - \+*x*
  - \+*x*
- - final
  - (0.0667 − *x*)
  - *x*
  - *x*

````````

**D** Substituting the expressions for the final values from this table into [Equation 16.18](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq05),

$$K_{\text{b}} = \frac{\lbrack\text{CH}_{3}\text{CO}_{2}\text{H}\rbrack\lbrack\text{OH}^{-}\rbrack}{\lbrack\text{CH}_{3}\text{CO}_{2}{}^{-}\rbrack} = \frac{(x)(x)}{0.0667 - x} \approx \frac{x^{2}}{0.0667}$$

We can obtain *K*<sub>b</sub> by rearranging [Equation 16.23](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq10) and substituting the known values:

$$K_{\text{b}} = \frac{K_{\text{w}}}{K_{\text{a}}} = \frac{1.01 \times 10^{- 14}}{1.74 \times 10^{- 5}} = 5.80 \times 10^{- 10} = \frac{x^{2}}{0.0667}$$

which we can solve to get *x* = 6.22 × 10<sup>−6</sup>. Thus \[OH<sup>−</sup>\] = 6.22 × 10<sup>−6</sup> M, and the pH of the final solution is 8.794 (part (a) in [Figure 16.19 \"The Titration of (a) a Weak Acid with a Strong Base and (b) a Weak Base with a Strong Acid\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s02-f01)). As expected for the titration of a weak acid, the pH at the equivalence point is greater than 7.00 because the product of the titration is a base, the acetate ion, which then reacts with water to produce OH<sup>−</sup>.

Exercise

Calculate the pH of a solution prepared by adding 45.0 mL of a 0.213 M HCl solution to 125.0 mL of a 0.150 M solution of ammonia. The p*K*<sub>b</sub> of ammonia is 4.75 at 25°C.

**Answer:** 9.23

As shown in part (b) in [Figure 16.19 \"The Titration of (a) a Weak Acid with a Strong Base and (b) a Weak Base with a Strong Acid\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s02-f01), the titration curve for NH<sub>3</sub>, a weak base, is the reverse of the titration curve for acetic acid. In particular, the pH at the equivalence point in the titration of a weak base is *less* than 7.00 because the titration produces an acid.

The identity of the weak acid or weak base being titrated strongly affects the shape of the titration curve. [Figure 16.20 \"Effect of Acid or Base Strength on the Shape of Titration Curves\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s02-s02-f01) illustrates the shape of titration curves as a function of the p*K*<sub>a</sub> or the p*K*<sub>b</sub>. As the acid or the base being titrated becomes weaker (its p*K*<sub>a</sub> or p*K*<sub>b</sub> becomes larger), the pH change around the equivalence point decreases significantly. With very dilute solutions, the curve becomes so shallow that it can no longer be used to determine the equivalence point.

(src-averill-1-0-ch16-s05-s02-s02-f01)=

Figure 16.20 Effect of Acid or Base Strength on the Shape of Titration Curves

![Figure 16.20 Effect of Acid or Base Strength on the Shape of Titration Curves](/images/section_20/ae709cefe9ca372604a92cb885627dcb.avif)

Unlike strong acids or bases, the shape of the titration curve for a weak acid or base depends on the p*K*<sub>a</sub> or p*K*<sub>b</sub> of the weak acid or base being titrated. (a) Solution pH as a function of the volume of 1.00 M NaOH added to 10.00 mL of 1.00 M solutions of weak acids with the indicated p*K*<sub>a</sub> values. (b) Solution pH as a function of the volume of 1.00 M HCl added to 10.00 mL of 1.00 M solutions of weak bases with the indicated p*K*<sub>b</sub> values. The shapes of the two sets of curves are essentially identical, but one is flipped vertically in relation to the other. Midpoints are indicated for the titration curves corresponding to p*K*<sub>a</sub> = 10 and p*K*<sub>b</sub> = 10.

One point in the titration of a weak acid or a weak base is particularly important: the midpoint[^chem-12] of a titration is defined as the point at which exactly enough acid (or base) has been added to neutralize one-half of the acid (or the base) originally present and occurs halfway to the equivalence point. The midpoint is indicated in part (a) in [Figure 16.20 \"Effect of Acid or Base Strength on the Shape of Titration Curves\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s02-s02-f01) and part (b) in [Figure 16.20 \"Effect of Acid or Base Strength on the Shape of Titration Curves\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s02-s02-f01) for the two shallowest curves. By definition, at the midpoint of the titration of an acid, \[HA\] = \[A<sup>−</sup>\]. Recall from [Equation 16.15](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq02) that the ionization constant for a weak acid is as follows:

$$K_{\text{a}} = \frac{\lbrack\text{H}_{3}\text{O}^{+}\rbrack\lbrack\text{A}^{-}\rbrack}{\text{[HA]}}$$

If \[HA\] = \[A<sup>−</sup>\], this reduces to *K*<sub>a</sub> = \[H<sub>3</sub>O<sup>+</sup>\]. Taking the negative logarithm of both sides,

−log *K*<sub>a</sub> = −log\[H<sub>3</sub>O<sup>+</sup>\]

From the definitions of p*K*<sub>a</sub> and pH, we see that this is identical to

Equation 16.52

p*K*<sub>a</sub> = pH

Thus *the pH at the midpoint of the titration of a weak acid is equal to the pK*<sub>a</sub> *of the weak acid*, as indicated in part (a) in [Figure 16.20 \"Effect of Acid or Base Strength on the Shape of Titration Curves\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s02-s02-f01) for the weakest acid where we see that the midpoint for p*K*<sub>a</sub> = 10 occurs at pH = 10. Titration methods can therefore be used to determine both the concentration *and* the p*K*<sub>a</sub> (or the p*K*<sub>b</sub>) of a weak acid (or a weak base).

````````````{important} Note the Pattern

The pH at the midpoint of the titration of a weak acid is equal to the p*K*<sub>a</sub> of the weak acid.

````````````

### Titrations of Polyprotic Acids or Bases

When a strong base is added to a solution of a polyprotic acid, the neutralization reaction occurs in stages. The most acidic group is titrated first, followed by the next most acidic, and so forth. If the p*K*<sub>a</sub> values are separated by at least three p*K*<sub>a</sub> units, then the overall titration curve shows well-resolved "steps" corresponding to the titration of each proton. A titration of the triprotic acid H<sub>3</sub>PO<sub>4</sub> with NaOH is illustrated in [Figure 16.21 \"Titration Curve for Phosphoric Acid (H\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s03-f01) and shows two well-defined steps: the first midpoint corresponds to p*K*<sub>a1</sub>, and the second midpoint corresponds to p*K*<sub>a2</sub>. Because HPO<sub>4</sub><sup>2−</sup> is such a weak acid, p*K*<sub>a3</sub> has such a high value that the third step cannot be resolved using 0.100 M NaOH as the titrant.

(src-averill-1-0-ch16-s05-s03-f01)=

Figure 16.21 Titration Curve for Phosphoric Acid (H<sub>3</sub>PO<sub>4</sub>), a Typical Polyprotic Acid

![Figure 16.21 Titration Curve for Phosphoric Acid (H 3 PO 4 ), a Typical Polyprotic Acid](/images/section_20/9e679e00ac436bc1b485369c9db8190f.avif)

The curve for the titration of 25.0 mL of a 0.100 M H<sub>3</sub>PO<sub>4</sub> solution with 0.100 M NaOH along with the species in solution at each *K*<sub>a</sub> is shown. Note the two distinct equivalence points corresponding to deprotonation of H<sub>3</sub>PO<sub>4</sub> at pH ≈ 4.6 and H<sub>2</sub>PO<sub>4</sub><sup>2−</sup> at pH ≈ 9.8. Because HPO<sub>4</sub><sup>2−</sup> is a very weak acid, the third equivalence point, at pH ≈ 13, is not well defined.

The titration curve for the reaction of a polyprotic base with a strong acid is the mirror image of the curve shown in [Figure 16.21 \"Titration Curve for Phosphoric Acid (H\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s03-f01). The initial pH is high, but as acid is added, the pH decreases in steps if the successive p*K*<sub>b</sub> values are well separated. [Table 16.4 \"Values of p\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s03-s03-t01) lists the ionization constants and p*K*<sub>a</sub> values for some common polyprotic acids and bases.

### Example 13

Calculate the pH of a solution prepared by adding 55.0 mL of a 0.120 M NaOH solution to 100.0 mL of a 0.0510 M solution of oxalic acid (HO<sub>2</sub>CCO<sub>2</sub>H), a diprotic acid (abbreviated as H<sub>2</sub>ox). Oxalic acid, the simplest dicarboxylic acid, is found in rhubarb and many other plants. Rhubarb leaves are toxic because they contain the calcium salt of the fully deprotonated form of oxalic acid, the oxalate ion (<sup>−</sup>O<sub>2</sub>CCO<sub>2</sub><sup>−</sup>, abbreviated ox<sup>2−</sup>).[^chem-13]

![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/42e0392dfe0461473dd9030b40b3deab.avif)

**Given:** volume and concentration of acid and base

**Asked for:** pH

**Strategy:**

**A** Calculate the initial millimoles of the acid and the base. Use a tabular format to determine the amounts of all the species in solution.

**B** Calculate the concentrations of all the species in the final solution. Use [Equation 16.16](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq03) to determine \[H<sup>+</sup>\] and convert this value to pH.

**Solution:**

**A** [Table 16.4 \"Values of p\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s03-s03-t01) gives the p*K*<sub>a</sub> values of oxalic acid as 1.25 and 3.81. Again we proceed by determining the millimoles of acid and base initially present:

$$100.0\ \cancel{\text{mL}}\left( \frac{0.0510\text{~mmol~H}_{2}\text{ox}}{\cancel{\text{mL}}} \right) = 5.10\text{~mmol~H}_{2}\text{ox}$$

$$55.0\ \cancel{\text{mL}}\left( \frac{0.120\text{~mmol~NaOH}}{\cancel{\text{mL}}} \right) = 6.60\text{~mmol~NaOH}$$

The strongest acid (H<sub>2</sub>ox) reacts with the base first. This leaves (6.60 − 5.10) = 1.50 mmol of OH<sup>−</sup> to react with Hox<sup>−</sup>, forming ox<sup>2−</sup> and H<sub>2</sub>O. The reactions can be written as follows:

$$\left. \underset{5.10\text{~mmol}}{\text{H}_{2}\text{ox}} + \underset{6.60\text{~mmol}}{\text{OH}^{-}}\rightarrow\underset{5.10\text{~mmol}}{\text{Hox}^{-}} + \underset{5.10\text{~mmol}}{\text{H}_{2}\text{O}} \right.$$

$$\left. \underset{5.10\text{~mmol}}{\text{Hox}^{-}} + \underset{1.50\text{~mmol}}{\text{OH}^{-}}\rightarrow\underset{1.50\text{~mmol}}{\text{ox}^{2 -}} + \underset{1.50\text{~mmol}}{\text{H}_{2}\text{O}} \right.$$

In tabular form,

````````{list-table}
:header-rows: 1

- -  
  - H<sub>2</sub>ox
  - OH<sup>−</sup>
  - Hox<sup>−</sup>
  - ox<sup>2−</sup>
- - initial
  - 5.10 mmol
  - 6.60 mmol
  - 0 mmol
  - 0 mmol
- - change (step 1)
  - −5.10 mmol
  - −5.10 mmol
  - +5.10 mmol
  - 0 mmol
- - final (step 1)
  - 0 mmol
  - 1.50 mmol
  - 5.10 mmol
  - 0 mmol
- - change (step 2)
  - &mdash;
  - −1.50 mmol
  - −1.50 mmol
  - +1.50 mmol
- - final
  - 0 mmol
  - 0 mmol
  - 3.60 mmol
  - 1.50 mmol

````````

**B** The equilibrium between the weak acid (Hox<sup>−</sup>) and its conjugate base (ox<sup>2−</sup>) in the final solution is determined by the magnitude of the second ionization constant, *K*<sub>a2</sub> = 10<sup>−3.81</sup> = 1.6 × 10<sup>−4</sup>. To calculate the pH of the solution, we need to know \[H<sup>+</sup>\], which is determined using exactly the same method as in the acetic acid titration in Example 12:

final volume of solution = 100.0 mL + 55.0 mL = 155.0 mL

Thus the concentrations of Hox<sup>−</sup> and ox<sup>2−</sup> are as follows:

$$\begin{aligned}
{\lbrack\text{Hox}^{-}\rbrack} & {= \frac{3.60\text{~mmol~Hox}^{-}}{155.0\text{~mL}} = 2.32 \times 10^{- 2}\text{~M}} \\
{\lbrack\text{ox}^{2 -}\rbrack} & {= \frac{1.50\text{~mmol~ox}^{2 -}}{155.0\text{~mL}} = 9.68 \times 10^{- 3}\text{~M}}
\end{aligned}$$

We can now calculate \[H<sup>+</sup>\] at equilibrium using the following equation:

$$K_{\text{a2}} = \frac{\lbrack\text{ox}^{2 -}\rbrack\lbrack\text{H}^{+}\rbrack}{\lbrack\text{Hox}^{-}\rbrack}$$

Rearranging this equation and substituting the values for the concentrations of Hox<sup>−</sup> and ox<sup>2−</sup>,

$$\lbrack\text{H}^{+}\rbrack = \frac{K_{\text{a2}}\lbrack\text{Hox}^{-}\rbrack}{\lbrack\text{ox}^{2 -}\rbrack} = \frac{(1.6 \times 10^{- 4})(2.32 \times 10^{- 2})}{9.68 \times 10^{- 3}} = 3.7 \times 10^{- 4}\text{~M}$$

So

pH = −log\[H<sup>+</sup>\] = −log(3.7 ×10<sup>−4</sup>) = 3.43

This answer makes chemical sense because the pH is between the first and second p*K*<sub>a</sub> values of oxalic acid, as it must be. We added enough hydroxide ion to completely titrate the first, more acidic proton (which should give us a pH greater than p*K*<sub>a1</sub>), but we added only enough to titrate less than half of the second, less acidic proton, with p*K*<sub>a2</sub>. If we had added exactly enough hydroxide to completely titrate the first proton plus half of the second, we would be at the midpoint of the second step in the titration, and the pH would be 3.81, equal to p*K*<sub>a2</sub>.

Exercise

Piperazine is a diprotic base used to control intestinal parasites ("worms") in pets and humans. A dog is given 500 mg (5.80 mmol) of piperazine (p*K*<sub>b1</sub> = 4.27, p*K*<sub>b2</sub> = 8.67). If the dog's stomach initially contains 100 mL of 0.10 M HCl (pH = 1.00), calculate the pH of the stomach contents after ingestion of the piperazine.

![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/56f474c4aff919d06fc8cf279a37608e.avif)

**Answer:** 4.9

### Indicators

In practice, most acid--base titrations are not monitored by recording the pH as a function of the amount of the strong acid or base solution used as the titrant. Instead, an acid--base indicator[^chem-14] is often used that, if carefully selected, undergoes a dramatic color change at the pH corresponding to the equivalence point of the titration. Indicators are weak acids or bases that exhibit intense colors that vary with pH. The conjugate acid and conjugate base of a good indicator have very different colors so that they can be distinguished easily. Some indicators are colorless in the conjugate acid form but intensely colored when deprotonated (phenolphthalein, for example), which makes them particularly useful.

We can describe the chemistry of indicators by the following general equation:

![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/74699a5b43ed2edd44465fa742cc07fd.avif)

where the protonated form is designated by HIn and the conjugate base by In<sup>−</sup>. The ionization constant for the deprotonation of indicator HIn is as follows:

Equation 16.53

$$K_{\text{in}} = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{In}^{-}\rbrack}{\text{[HIn]}}$$

The p*K*<sub>in</sub> (its p*K*<sub>a</sub>) determines the pH at which the indicator changes color.

Many different substances can be used as indicators, depending on the particular reaction to be monitored. For example, red cabbage juice contains a mixture of colored substances that change from deep red at low pH to light blue at intermediate pH to yellow at high pH ([Figure 16.22 \"Naturally Occurring pH Indicators in Red Cabbage Juice\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s04-f01)). In all cases, though, a good indicator must have the following properties:

- The color change must be easily detected.
- The color change must be rapid.
- The indicator molecule must not react with the substance being titrated.
- To minimize errors, the indicator should have a p*K*<sub>in</sub> that is within one pH unit of the expected pH at the equivalence point of the titration.

(src-averill-1-0-ch16-s05-s04-f01)=

Figure 16.22 Naturally Occurring pH Indicators in Red Cabbage Juice

![Seven red-cabbage indicator solutions changing from red through purple and green to yellow as pH increases from left to right](/images/replacements/red-cabbage-indicator.avif)

Red-cabbage juice contains pigments whose color depends on pH. In this series, pH increases from left to right and the color changes from red through purple and green to yellow. Exact pH values are not specified for the photographed samples.

*Photograph credits:* [Red cabbage indicator.jpg](https://commons.wikimedia.org/wiki/File:Red_cabbage_indicator.jpg), Epaenurk ([CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)).

Synthetic indicators have been developed that meet these criteria and cover virtually the entire pH range. [Figure 16.23 \"Some Common Acid--Base Indicators\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s04-f02) shows the approximate pH range over which some common indicators change color and their change in color. In addition, some indicators (such as thymol blue) are polyprotic acids or bases, which change color twice at widely separated pH values.

(src-averill-1-0-ch16-s05-s04-f02)=

Figure 16.23 Some Common Acid--Base Indicators

![Figure 16.23 Some Common Acid--Base Indicators](/images/section_20/d628380e149e582ed0acfc705ef3622b.avif)

Approximate colors are shown, along with p*K*<sub>in</sub> values and the pH range over which the color changes.

It is important to be aware that an indicator does not change color abruptly at a particular pH value; instead, it actually undergoes a pH titration just like any other acid or base. As the concentration of HIn decreases and the concentration of In<sup>−</sup> increases, the color of the solution slowly changes from the characteristic color of HIn to that of In<sup>−</sup>. As we will see in [Section 16.6 \"Buffers\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06), the \[In<sup>−</sup>\]/\[HIn\] ratio changes from 0.1 at a pH one unit *below* p*K*<sub>in</sub> to 10 at a pH one unit *above* p*K*<sub>in</sub>. Thus most indicators change color over a pH range of about two pH units.

We have stated that a good indicator should have a p*K*<sub>in</sub> value that is close to the expected pH at the equivalence point. For a strong acid--strong base titration, the choice of the indicator is not especially critical due to the very large change in pH that occurs around the equivalence point. In contrast, using the wrong indicator for a titration of a weak acid or a weak base can result in relatively large errors, as illustrated in [Figure 16.24 \"Choosing the Correct Indicator for an Acid--Base Titration\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s04-f03). This figure shows plots of pH versus volume of base added for the titration of 50.0 mL of a 0.100 M solution of a strong acid (HCl) and a weak acid (acetic acid) with 0.100 M NaOH. The pH ranges over which two common indicators (methyl red, p*K*<sub>in</sub> = 5.0, and phenolphthalein, p*K*<sub>in</sub> = 9.5) change color are also shown. The horizontal bars indicate the pH ranges over which both indicators change color cross the HCl titration curve, where it is almost vertical. Hence both indicators change color when essentially the same volume of NaOH has been added (about 50 mL), which corresponds to the equivalence point. In contrast, the titration of acetic acid will give very different results depending on whether methyl red or phenolphthalein is used as the indicator. Although the pH range over which phenolphthalein changes color is slightly greater than the pH at the equivalence point of the strong acid titration, the error will be negligible due to the slope of this portion of the titration curve. Just as with the HCl titration, the phenolphthalein indicator will turn pink when about 50 mL of NaOH has been added to the acetic acid solution. In contrast, methyl red begins to change from red to yellow around pH 5, which is near the *midpoint* of the acetic acid titration, not the equivalence point. Adding only about 25--30 mL of NaOH will therefore cause the methyl red indicator to change color, resulting in a huge error.

(src-averill-1-0-ch16-s05-s04-f03)=

Figure 16.24 Choosing the Correct Indicator for an Acid--Base Titration

![Figure 16.24 Choosing the Correct Indicator for an Acid--Base Titration](/images/section_20/b012c20b81290297f75310a27d1e4841.avif)

The graph shows the results obtained using two indicators (methyl red and phenolphthalein) for the titration of 0.100 M solutions of a strong acid (HCl) and a weak acid (acetic acid) with 0.100 M NaOH. Due to the steepness of the titration curve of a strong acid around the equivalence point, either indicator will rapidly change color at the equivalence point for the titration of the strong acid. In contrast, the p*K*<sub>in</sub> for methyl red (5.0) is very close to the p*K*<sub>a</sub> of acetic acid (4.76); the midpoint of the color change for methyl red occurs near the midpoint of the titration, rather than at the equivalence point.

In general, for titrations of strong acids with strong bases (and vice versa), any indicator with a p*K*<sub>in</sub> between about 4.0 and 10.0 will do. For the titration of a weak acid, however, the pH at the equivalence point is greater than 7.0, so an indicator such as phenolphthalein or thymol blue, with p*K*<sub>in</sub> \> 7.0, should be used. Conversely, for the titration of a weak base, where the pH at the equivalence point is less than 7.0, an indicator such as methyl red or bromocresol blue, with p*K*<sub>in</sub> \< 7.0, should be used.

The existence of many different indicators with different colors and p*K*<sub>in</sub> values also provides a convenient way to estimate the pH of a solution without using an expensive electronic pH meter and a fragile pH electrode. Paper or plastic strips impregnated with combinations of indicators are used as "pH paper," which allows you to estimate the pH of a solution by simply dipping a piece of pH paper into it and comparing the resulting color with the standards printed on the container ([Figure 16.25 \"pH Paper\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05-s04-f04)).

(src-averill-1-0-ch16-s05-s04-f04)=

Figure 16.25 pH Paper

![An indicator strip with four colored pads compared with the matching printed pH reference chart](/images/replacements/ph-indicator-paper.avif)

An indicator strip is compared with its matching pH reference chart. The combination of colors on the strip is used to estimate the pH of a solution.

*Photograph credits:* [PH indicator paper.jpg](https://commons.wikimedia.org/wiki/File:PH_indicator_paper.jpg), Michael Krahe ([CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)).

````````````{important} Summary

The shape of a **titration curve**, a plot of pH versus the amount of acid or base added, provides important information about what is occurring in solution during a titration. The shapes of titration curves for weak acids and bases depend dramatically on the identity of the compound. The **equivalence point** of an acid--base titration is the point at which exactly enough acid or base has been added to react completely with the other component. The equivalence point in the titration of a strong acid or a strong base occurs at pH 7.0. In titrations of weak acids or weak bases, however, the pH at the equivalence point is greater or less than 7.0, respectively. The pH tends to change more slowly before the equivalence point is reached in titrations of weak acids and weak bases than in titrations of strong acids and strong bases. The pH at the **midpoint**, the point halfway on the titration curve to the equivalence point, is equal to the p*K*<sub>a</sub> of the weak acid or the p*K*<sub>b</sub> of the weak base. Thus titration methods can be used to determine both the concentration *and* the p*K*<sub>a</sub> (or the p*K*<sub>b</sub>) of a weak acid (or a weak base). **Acid--base indicators** are compounds that change color at a particular pH. They are typically weak acids or bases whose changes in color correspond to deprotonation or protonation of the indicator itself.

````````````

````````````{important} Key Takeaway

- Plots of acid--base titrations generate titration curves that can be used to calculate the pH, the pOH, the p*K*<sub>a</sub>, and the p*K*<sub>b</sub> of the system.

````````````

### Conceptual Problems

1.  Why is the portion of the titration curve that lies below the equivalence point of a solution of a weak acid displaced upward relative to the titration curve of a strong acid? How are the slopes of the curves different at the equivalence point? Why?

2.  Predict whether each solution will be neutral, basic, or acidic at the equivalence point of each titration.

    1.  An aqueous solution of NaOH is titrated with 0.100 M HCl.
    2.  An aqueous solution of ethylamine (CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub>) is titrated with 0.150 M HNO<sub>3</sub>
    3.  An aqueous solution of aniline hydrochloride (C<sub>6</sub>H<sub>5</sub>NH<sub>3</sub><sup>+</sup>Cl<sup>−</sup>) is titrated with 0.050 M KOH.

3.  The p*K*<sub>a</sub> values of phenol red, bromophenol blue, and phenolphthalein are 7.4, 4.1, and 9.5, respectively. Which indicator is best suited for each acid--base titration?

    1.  titrating a solution of Ba(OH)<sub>2</sub> with 0.100 M HCl
    2.  titrating a solution of trimethylamine (Me<sub>3</sub>N) with 0.150 M HNO<sub>3</sub>
    3.  titrating a solution of aniline hydrochloride (C<sub>6</sub>H<sub>5</sub>NH<sub>3</sub><sup>+</sup>Cl<sup>−</sup>) with 0.050 M KOH

4.  For the titration of any strong acid with any strong base, the pH at the equivalence point is 7.0. Why is this not usually the case in titrations of weak acids or weak bases?

5.  Why are the titration curves for a strong acid with a strong base and a weak acid with a strong base identical in shape above the equivalence points but not below?

6.  Describe what is occurring on a molecular level during the titration of a weak acid, such as acetic acid, with a strong base, such as NaOH, at the following points along the titration curve. Which of these points corresponds to pH = p*K*<sub>a</sub>?

    1.  at the beginning of the titration
    2.  at the midpoint of the titration
    3.  at the equivalence point
    4.  when excess titrant has been added

7.  On a molecular level, describe what is happening during the titration of a weak base, such as ammonia, with a strong acid, such as HCl, at the following points along the titration curve. Which of these points corresponds to pOH = p*K*<sub>b</sub>?

    1.  at the beginning of the titration
    2.  at the midpoint of the titration
    3.  at the equivalence point
    4.  when excess titrant has been added

8.  For the titration of a weak acid with a strong base, use the *K*<sub>a</sub> expression to show that pH = p*K*<sub>a</sub> at the midpoint of the titration.

9.  Chemical indicators can be used to monitor pH rapidly and inexpensively. Nevertheless, electronic methods are generally preferred. Why?

10. Why does adding ammonium chloride to a solution of ammonia in water decrease the pH of the solution?

11. Given the equilibrium system CH<sub>3</sub>CO<sub>2</sub>H(aq) ⇌ CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>(aq) + H<sup>+</sup>(aq), explain what happens to the position of the equilibrium and the pH in each case.

    1.  Dilute HCl is added.
    2.  Dilute NaOH is added.
    3.  Solid sodium acetate is added.

12. Given the equilibrium system CH<sub>3</sub>NH<sub>2</sub>(aq) + H<sub>2</sub>O(l) ⇌ CH<sub>3</sub>NH<sub>3</sub><sup>+</sup>(aq) + OH<sup>−</sup>(aq), explain what happens to the position of the equilibrium and the pH in each case.

    1.  Dilute HCl is added.
    2.  Dilute NaOH is added.
    3.  Solid CH<sub>3</sub>NH<sub>3</sub><sup>+</sup>Cl<sup>−</sup> is added.

### Answer

1.  
2.  
3.  
4.  
5.  
6.  
7.  
8.  
9.  
10. 
11. 1.  shifts to left; pH decreases
    2.  shifts to right; pH increases
    3.  shifts to left; pH increases
12. 

### Numerical Problems

1.  Calculate the pH of each solution.

    1.  A volume of 25.0 mL of 6.09 M HCl is added to 100.0 mL of distilled water
    2.  A volume of 5.0 mL of 2.55 M NaOH is added to 75.0 mL of distilled water.

2.  What is the pH of a solution prepared by mixing 50.0 mL of 0.225 M HCl with 100.0 mL of a 0.184 M solution of NaOH?

3.  What volume of 0.50 M HCl is needed to completely neutralize 25.00 mL of 0.86 M NaOH?

4.  Calculate the final pH when each pair of solutions is mixed.

    1.  100 mL of 0.105 M HCl and 100 mL of 0.115 M sodium acetate
    2.  50 mL of 0.10 M HCl and 100 mL of 0.15 M sodium acetate
    3.  100 mL of 0.109 M acetic acid and 100 mL of 0.118 M NaOH
    4.  100 mL of 0.998 M acetic acid and 50.0 mL of 0.110 M NaOH

5.  Calculate the final pH when each pair of solutions is mixed.

    1.  100 mL of 0.983 M HCl and 100 mL of 0.102 M sodium fluoride
    2.  50.0 mL of 0.115 M HCl and 100 mL of 0.109 M sodium fluoride
    3.  100 mL of 0.106 M hydrofluoric acid and 50.0 mL of 0.996 M NaOH
    4.  100 mL of 0.107 M sodium acetate and 50.0 mL of 0.987 M acetic acid

6.  Calcium carbonate is a major contributor to the "hardness" of water. The amount of CaCO<sub>3</sub> in a water sample can be determined by titrating the sample with an acid, such as HCl, which produces water and CO<sub>2</sub>. Write a balanced chemical equation for this reaction. Generate a plot of solution pH versus volume of 0.100 M HCl added for the titration of a solution of 250 mg of CaCO<sub>3</sub> in 200.0 mL of water with 0.100 M HCl; assume that the HCl solution is added in 5.00 mL increments. What volume of HCl corresponds to the equivalence point?

7.  For a titration of 50.0 mL of 0.288 M NaOH, you would like to prepare a 0.200 M HCl solution. The only HCl solution available to you, however, is 12.0 M.

    1.  How would you prepare 500 mL of a 0.200 M HCl solution?
    2.  Approximately what volume of your 0.200 M HCl solution is needed to neutralize the NaOH solution?
    3.  After completing the titration, you find that your "0.200 M" HCl solution is actually 0.187 M. What was the exact volume of titrant used in the neutralization?

8.  While titrating 50.0 mL of a 0.582 M solution of HCl with a solution labeled "0.500 M KOH," you overshoot the endpoint. To correct the problem, you add 10.00 mL of the HCl solution to your flask and then carefully continue the titration. The total volume of titrant needed for neutralization is 71.9 mL.

    1.  What is the actual molarity of your KOH solution?
    2.  What volume of titrant was needed to neutralize 50.0 mL of the acid?

9.  Complete the following table and generate a titration curve showing the pH versus volume of added base for the titration of 50.0 mL of 0.288 M HCl with 0.321 M NaOH. Clearly indicate the equivalence point.

    ````````{list-table}
    :header-rows: 0

    - - Base Added (mL)
      - 10.0
      - 30.0
      - 40.0
      - 45.0
      - 50.0
      - 55.0
      - 65.0
      - 75.0
    - - pH
      -  
      -  
      -  
      -  
      -  
      -  
      -  
      -  

    ````````

10. The following data were obtained while titrating 25.0 mL of 0.156 M NaOH with a solution labeled "0.202 M HCl." Plot the pH versus volume of titrant added. Then determine the equivalence point from your graph and calculate the exact concentration of your HCl solution.

    ````````{list-table}
    :header-rows: 0

    - - Volume of HCl (mL)
      - 5
      - 10
      - 15
      - 20
      - 25
      - 30
      - 35
    - - pH
      - 11.46
      - 11.29
      - 10.98
      - 4.40
      - 2.99
      - 2.70
      - 2.52

    ````````

11. Fill in the data for the titration of 50.0 mL of 0.241 M formic acid with 0.0982 M KOH. The p*K*<sub>a</sub> of formic acid is 3.75. What is the pH of the solution at the equivalence point?

    ````````{list-table}
    :header-rows: 0

    - - Volume of Base Added (mL)
      - 0
      - 5
      - 10
      - 15
      - 20
      - 25
    - - pH
      -  
      -  
      -  
      -  
      -  
      -  

    ````````

12. Glycine hydrochloride, which contains the fully protonated form of the amino acid glycine, has the following structure:

    ![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/844d8716ebe3baa19ec957ef57e808d3.avif)

    It is a strong electrolyte that completely dissociates in water. Titration with base gives two equivalence points: the first corresponds to the deprotonation of the carboxylic acid group and the second to loss of the proton from the ammonium group. The corresponding equilibrium equations are as follows:

    $$\begin{array}{ll}
    \left. {}^{+}\text{NH}_{3} - \text{CH}_{2} - \text{CO}_{2}\text{H(aq)}\rightleftharpoons \right. & {\text{p}K_{\text{a1}} = 2.3} \\
    {\quad{{}_{}^{+}\text{N}}\text{H}_{3} - \text{CH}_{2} - \text{CO}_{2}{}^{-}\text{(aq)} + \text{H}^{+}} & \\
    \left. {}^{+}\text{NH}_{3} - \text{CH}_{2} - \text{CO}_{2}{}^{-}\text{(aq)}\rightleftharpoons \right. & {\text{p}K_{\text{a2}} = 9.6} \\
    {\quad\text{NH}_{2} - \text{CH}_{2} - \text{COO}^{-}\text{(aq)} + \text{H}^{+}} & 
    \end{array}$$

    1.  Given 50.0 mL of solution that is 0.430 M glycine hydrochloride, how many milliliters of 0.150 M KOH are needed to fully deprotonate the carboxylic acid group?
    2.  How many additional milliliters of KOH are needed to deprotonate the ammonium group?
    3.  What is the pH of the solution at each equivalence point?
    4.  How many milliliters of titrant are needed to obtain a solution in which glycine has no net electrical charge? The pH at which a molecule such as glycine has no net charge is its *isoelectric point*. What is the isoelectric point of glycine?

13. What is the pH of a solution prepared by adding 38.2 mL of 0.197 M HCl to 150.0 mL of 0.242 M pyridine? The p*K*<sub>b</sub> of pyridine is 8.77.

14. What is the pH of a solution prepared by adding 40.3 mL of 0.289 M NaOH to 150.0 mL of 0.564 M succinic acid (HO<sub>2</sub>CCH<sub>2</sub>CH<sub>2</sub>CO<sub>2</sub>H)? (For succinic acid, p*K*<sub>a1</sub> = 4.21 and p*K*<sub>a2</sub> = 5.64).

15. Calculate the pH of a 0.15 M solution of malonic acid (HO<sub>2</sub>CCH<sub>2</sub>CO<sub>2</sub>H), whose p*K*<sub>a</sub> values are as follows: p*K*<sub>a1</sub> = 2.85 and p*K*<sub>a2</sub> = 5.70.

### Answers

1.  

2.  

3.  43 mL

4.  

5.  

6.  

7.  1.  dilute 8.33 mL of 12.0 M HCl to 500.0 mL
    2.  72 mL
    3.  77.0 mL

8.  

9.  

10. 

11. pH at equivalence point = 8.28

    ````````{list-table}
    :header-rows: 0

    - - Volume of Base Added (mL)
      - 0
      - 5
      - 10
      - 15
      - 20
      - 25
    - - pH
      - 2.19
      - 2.38
      - 2.70
      - 2.89
      - 3.04
      - 3.15

    ````````

12. 

13. 

14. 

15. 1.85

(src-averill-1-0-ch16-s06)=

## 16.6 Buffers

````````````{note} Learning Objectives

1.  To understand how adding a common ion affects the position of an acid--base equilibrium.
2.  To know how to use the Henderson-Hasselbalch equation to calculate the pH of a buffer.

````````````

Buffers[^chem-15] are solutions that maintain a relatively constant pH when an acid or a base is added. They therefore protect, or "buffer," other molecules in solution from the effects of the added acid or base. Buffers contain either a weak acid (HA) and its conjugate base (A<sup>−</sup>) or a weak base (B) and its conjugate acid (BH<sup>+</sup>), and they are critically important for the proper functioning of biological systems. In fact, every biological fluid is buffered to maintain its physiological pH.

### The Common Ion Effect

To understand how buffers work, let's look first at how the ionization equilibrium of a weak acid is affected by adding either the conjugate base of the acid or a strong acid (a source of H<sup>+</sup>). Le Châtelier's principle can be used to predict the effect on the equilibrium position of the solution.

A typical buffer used in biochemistry laboratories contains acetic acid and a salt such as sodium acetate. Recall that the dissociation reaction of acetic acid is as follows:

(src-averill-1-0-ch16-s06-s01-eq01)=

Equation 16.54

$$\left. \text{CH}_{3}\text{CO}_{2}\text{H(aq)}\rightleftharpoons\text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} + \text{H}^{+}\text{(aq)} \right.$$

and the equilibrium constant expression is as follows:

Equation 16.55

$$K_{\text{a}} = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{CH}_{3}\text{CO}_{2}\rbrack}{\lbrack\text{CH}_{3}\text{CO}_{2}\text{H}\rbrack}$$

Sodium acetate (CH<sub>3</sub>CO<sub>2</sub>Na) is a strong electrolyte that ionizes completely in aqueous solution to produce Na<sup>+</sup> and CH<sub>3</sub>CO<sub>2</sub><sup>−</sup> ions. If sodium acetate is added to a solution of acetic acid, Le Châtelier's principle predicts that the equilibrium in [Equation 16.54](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s01-eq01) will shift to the left, consuming some of the added CH<sub>3</sub>CO<sub>2</sub><sup>−</sup> and some of the H<sup>+</sup> ions originally present in solution:

$$\underset{+ \text{~CH}_{3}\text{CO}_{2}{}^{-}}{\overset{\text{CH}_{3}\text{CO}_{2}\text{H(aq)}\rightleftharpoons\text{CH}_{3}\text{CO}_{2}{}^{-}\text{(aq)} + \text{H}^{+}\text{(aq)}}{\leftarrow}}$$

Because Na<sup>+</sup> is a spectator ion, it has no effect on the position of the equilibrium and can be ignored. The addition of sodium acetate produces a new equilibrium composition, in which \[H<sup>+</sup>\] is less than the initial value. Because \[H<sup>+</sup>\] has decreased, the pH will be higher. Thus adding a salt of the conjugate base to a solution of a weak acid increases the pH. This makes sense because sodium acetate is a base, and adding *any* base to a solution of a weak acid should increase the pH.

If we instead add a strong acid such as HCl to the system, \[H<sup>+</sup>\] increases. Once again the equilibrium is temporarily disturbed, but the excess H<sup>+</sup> ions react with the conjugate base (CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>), whether from the parent acid or sodium acetate, to drive the equilibrium to the left. The net result is a new equilibrium composition that has a lower \[CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>\] than before. In both cases, *only the equilibrium composition has changed; the ionization constant K*<sub>*a*</sub> *for acetic acid remains the same*. Adding a strong electrolyte that contains one ion in common with a reaction system that is at equilibrium, in this case CH<sub>3</sub>CO<sub>2</sub><sup>−</sup>, will therefore shift the equilibrium in the direction that reduces the concentration of the common ion. The shift in equilibrium is called the common ion effect[^chem-16].

````````````{important} Note the Pattern

Adding a common ion to a system at equilibrium affects the equilibrium composition but not the ionization constant.

````````````

### Example 14

In [Section 16.4 \"Quantitative Aspects of Acid--Base Equilibriums\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s04), we calculated that a 0.150 M solution of formic acid at 25°C (p*K*<sub>a</sub> = 3.75) has a pH of 2.28 and is 3.5% ionized.

1.  Is there a change to the pH of the solution if enough solid sodium formate is added to make the final formate concentration 0.100 M (assume that the formic acid concentration does not change)?
2.  What percentage of the formic acid is ionized if 0.200 M HCl is added to the system?

**Given:** solution concentration and pH, p*K*<sub>a</sub>, and percent ionization of acid; final concentration of conjugate base or strong acid added

**Asked for:** pH and percent ionization of formic acid

**Strategy:**

**A** Write a balanced equilibrium equation for the ionization equilibrium of formic acid. Tabulate the initial concentrations, the changes, and the final concentrations.

**B** Substitute the expressions for the final concentrations into the expression for *K*<sub>a</sub>. Calculate \[H<sup>+</sup>\] and the pH of the solution.

**C** Construct a table of concentrations for the dissociation of formic acid. To determine the percent ionization, determine the anion concentration, divide it by the initial concentration of formic acid, and multiply the result by 100.

**Solution:**

1.  **A** Because sodium formate is a strong electrolyte, it ionizes completely in solution to give formate and sodium ions. The Na<sup>+</sup> ions are spectator ions, so they can be ignored in the equilibrium equation. Because water is both a much weaker acid than formic acid and a much weaker base than formate, the acid--base properties of the solution are determined solely by the formic acid ionization equilibrium:

    $$\left. \text{HCO}_{2}\text{H(aq)}\rightleftharpoons\text{HCO}_{2}{}^{-}\text{(aq)} + \text{H}^{+}\text{(aq)} \right.$$

    The initial concentrations, the changes in concentration that occur as equilibrium is reached, and the final concentrations can be tabulated.

    ````````{list-table}
    :header-rows: 2

    - - $\left. \text{HCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{2}{}^{-}\text{(aq)} \right.$
      - $\left. \text{HCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{2}{}^{-}\text{(aq)} \right.$
      - $\left. \text{HCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{2}{}^{-}\text{(aq)} \right.$
      - $\left. \text{HCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{2}{}^{-}\text{(aq)} \right.$
    - -  
      - \[HCO<sub>2</sub>H\]
      - \[H<sup>+</sup>\]
      - \[HCO<sub>2</sub><sup>−</sup>\]
    - - initial
      - 0.150
      - 1.00 × 10<sup>−7</sup>
      - 0.100
    - - change
      - −*x*
      - \+*x*
      - \+*x*
    - - final
      - (0.150 − *x*)
      - *x*
      - (0.100 + *x*)

    ````````

    **B** We substitute the expressions for the final concentrations into the equilibrium constant expression and make our usual simplifying assumptions, so

    $$K_{\text{a}} = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{HCO}_{2}{}^{-}\rbrack}{\lbrack\text{HCO}_{2}\text{H}\rbrack} = \frac{(x)(0.100 + x)}{0.150 - x} = \frac{x(0.100)}{0.150} = 10^{- 3.75} = 1.8 \times 10^{- 4}$$

    Rearranging and solving for *x*,

    $$x = (1.8 \times 10^{- 4}) \times \frac{0.150\text{~M}}{0.100\text{~M}} = 2.7 \times 10^{- 4} = \lbrack\text{H}^{+}\rbrack$$

    The value of *x* is small compared with 0.150 or 0.100 M, so our assumption about the extent of ionization is justified. Moreover, *K*<sub>a</sub>*C*<sub>HA</sub> = (1.8 × 10<sup>−4</sup>)(0.150) = 2.7 × 10<sup>−5</sup>, which is greater than 1.0 × 10<sup>−6</sup>, so again, our assumption is justified. The final pH is −log(2.7 × 10<sup>−4</sup>) = 3.57, compared with the initial value of 2.29. Thus adding a salt containing the conjugate base of the acid has increased the pH of the solution, as we expect based on Le Châtelier's principle; the stress on the system has been relieved by the consumption of H<sup>+</sup> ions, driving the equilibrium to the left.

2.  **C** Because HCl is a strong acid, it ionizes completely, and chloride is a spectator ion that can be neglected. Thus the only relevant acid--base equilibrium is again the dissociation of formic acid, and initially the concentration of formate is zero. We can construct a table of initial concentrations, changes in concentration, and final concentrations.

    ````````{list-table}
    :header-rows: 2

    - - $\left. \text{HCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{2}{}^{-}\text{(aq)} \right.$
      - $\left. \text{HCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{2}{}^{-}\text{(aq)} \right.$
      - $\left. \text{HCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{2}{}^{-}\text{(aq)} \right.$
      - $\left. \text{HCO}_{2}\text{H(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{2}{}^{-}\text{(aq)} \right.$
    - -  
      - \[HCO<sub>2</sub>H\]
      - \[H<sup>+</sup>\]
      - \[HCO<sub>2</sub><sup>−</sup>\]
    - - initial
      - 0.150
      - 0.200
      - 0
    - - change
      - −*x*
      - \+*x*
      - \+*x*
    - - final
      - (0.150 − *x*)
      - (0.200 + *x*)
      - *x*

    ````````

    To calculate the percentage of formic acid that is ionized under these conditions, we have to determine the final \[HCO<sub>2</sub><sup>−</sup>\]. We substitute final concentrations into the equilibrium constant expression and make the usual simplifying assumptions, so

    $$K_{\text{a}} = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{HCO}_{2}{}^{-}\rbrack}{\lbrack\text{HCO}_{2}\text{H}\rbrack} = \frac{(0.200 + x)(x)}{0.150 - x} = \frac{x(0.200)}{0.150} = 1.80 \times 10^{- 4}$$

    Rearranging and solving for *x*,

    $$x = (1.80 \times 10^{- 4}) \times \frac{0.150\text{~M}}{0.200\text{~M}} = 1.35 \times 10^{- 4} = \lbrack\text{HCO}_{2}{}^{-}\rbrack$$

    Once again, our simplifying assumptions are justified. The percent ionization of formic acid is as follows:

    $$\text{percent~ionization} = \frac{1.35 \times 10^{- 4}\text{~M}}{0.150\text{~M}} \times 100 = 0.0900\%$$

    Adding the strong acid to the solution, as shown in the table, decreased the percent ionization of formic acid by a factor of approximately 38 (3.45%/0.0900%). Again, this is consistent with Le Châtelier's principle: adding H<sup>+</sup> ions drives the dissociation equlibrium to the left.

Exercise

As you learned in Example 8, a 0.225 M solution of ethylamine (CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub>, p*K*<sub>b</sub> = 3.19) has a pH of 12.08 and a percent ionization of 5.4% at 20°C. Calculate the following:

1.  the pH of the solution if enough solid ethylamine hydrochloride (EtNH<sub>3</sub>Cl) is added to make the solution 0.100 M in EtNH<sub>3</sub><sup>+</sup>
2.  the percentage of ethylamine that is ionized if enough solid NaOH is added to the original solution to give a final concentration of 0.050 M NaOH

**Answer:**

1.  11.16
2.  1.3%

Now let's suppose we have a buffer solution that contains equimolar concentrations of a weak base (B) and its conjugate acid (BH<sup>+</sup>). The general equation for the ionization of a weak base is as follows:

(src-averill-1-0-ch16-s06-s01-eq03)=

Equation 16.56

$$\left. \text{B(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{BH}^{+}\text{(aq)} + \text{OH}^{-}\text{(aq)} \right.$$

If the equilibrium constant for the reaction as written in [Equation 16.56](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s01-eq03) is small, for example *K*<sub>b</sub> = 10<sup>−5</sup>, then the equilibrium constant for the reverse reaction is very large: *K* = 1/*K*<sub>b</sub> = 10<sup>5</sup>. Adding a strong base such as OH<sup>−</sup> to the solution therefore causes the equilibrium in [Equation 16.56](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s01-eq03) to shift to the left, consuming the added OH<sup>−</sup>. As a result, the OH<sup>−</sup> ion concentration in solution remains relatively constant, and the pH of the solution changes very little. Le Châtelier's principle predicts the same outcome: when the system is stressed by an increase in the OH<sup>−</sup> ion concentration, the reaction will proceed to the left to counteract the stress.

If the p*K*<sub>b</sub> of the base is 5.0, the p*K*<sub>a</sub> of its conjugate acid is p*K*<sub>a</sub> = p*K*<sub>w</sub> − p*K*<sub>b</sub> = 14.0 -- 5.0 = 9.0. Thus the equilibrium constant for ionization of the conjugate acid is even smaller than that for ionization of the base. The ionization reaction for the conjugate acid of a weak base is written as follows:

(src-averill-1-0-ch16-s06-s01-eq04)=

Equation 16.57

$$\left. \text{BH}^{+}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{B(aq)} + \text{H}_{3}\text{O}^{+}\text{(aq)} \right.$$

Again, the equilibrium constant for the reverse of this reaction is very large: *K* = 1/*K*<sub>a</sub> = 10<sup>9</sup>. If a strong acid is added, it is neutralized by reaction with the base as the reaction in [Equation 16.57](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s01-eq04) shifts to the left. As a result, the H<sup>+</sup> ion concentration does not increase very much, and the pH changes only slightly. In effect, a buffer solution behaves somewhat like a sponge that can absorb H<sup>+</sup> and OH<sup>−</sup> ions, thereby preventing large changes in pH when appreciable amounts of strong acid or base are added to a solution.

Buffers are characterized by the *pH range* over which they can maintain a more or less constant pH and by their buffer capacity[^chem-17], the amount of strong acid or base that can be absorbed before the pH changes significantly. Although the useful pH range of a buffer depends strongly on the chemical properties of the weak acid and weak base used to prepare the buffer (i.e., on *K*), its buffer capacity depends solely on the concentrations of the species in the buffered solution. The more concentrated the buffer solution, the greater its buffer capacity. As illustrated in [Figure 16.26 \"Effect of Buffer Concentration on the Capacity of a Buffer\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s01-f01), when NaOH is added to solutions that contain different concentrations of an acetic acid/sodium acetate buffer, the observed change in the pH of the buffer is inversely proportional to the concentration of the buffer. If the buffer capacity is 10 times larger, then the buffer solution can absorb 10 times more strong acid or base before undergoing a significant change in pH.

(src-averill-1-0-ch16-s06-s01-f01)=

Figure 16.26 Effect of Buffer Concentration on the Capacity of a Buffer

![Figure 16.26 Effect of Buffer Concentration on the Capacity of a Buffer](/images/section_20/ebb92f98ee5a0651f9bde261508ea77f.avif)

A buffer maintains a relatively constant pH when acid or base is added to a solution. The addition of even tiny volumes of 0.10 M NaOH to 100.0 mL of distilled water results in a very large change in pH. As the concentration of a 50:50 mixture of sodium acetate/acetic acid buffer in the solution is increased from 0.010 M to 1.00 M, the change in the pH produced by the addition of the same volume of NaOH solution decreases steadily. For buffer concentrations of at least 0.500 M, the addition of even 25 mL of the NaOH solution results in only a relatively small change in pH.

### Calculating the pH of a Buffer

The pH of a buffer can be calculated from the concentrations of the weak acid and the weak base used to prepare it, the concentration of the conjugate base and conjugate acid, and the p*K*<sub>a</sub> or p*K*<sub>b</sub> of the weak acid or weak base. The procedure is analogous to that used in Example 14 to calculate the pH of a solution containing known concentrations of formic acid and formate.

An alternative method frequently used to calculate the pH of a buffer solution is based on a rearrangement of the equilibrium equation for the dissociation of a weak acid. The simplified ionization reaction is $\left. \text{HA}\rightleftharpoons\text{H}^{+} + \text{A}^{-}\text{,} \right.$ for which the equilibrium constant expression is as follows:

Equation 16.58

$$K_{\text{a}} = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{A}^{-}\rbrack}{\text{[HA]}}$$

This equation can be rearranged as follows:

Equation 16.59

$$\lbrack\text{H}^{+}\rbrack = \frac{K_{\text{a}}\text{[HA]}}{\lbrack\text{A}^{-}\rbrack}$$

Taking the logarithm of both sides and multiplying both sides by −1,

(src-averill-1-0-ch16-s06-s02-eq03)=

Equation 16.60

$$- \log\lbrack\text{H}^{+}\rbrack = - \log\ K_{\text{a}} - \log\left( \frac{\text{[HA]}}{\lbrack\text{A}^{-}\rbrack} \right) = - \log K_{\text{a}} + \log\left( \frac{\lbrack\text{A}^{-}\rbrack}{\text{[HA]}} \right)$$

Replacing the negative logarithms in [Equation 16.60](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s02-eq03),

(src-averill-1-0-ch16-s06-s02-eq04)=

Equation 16.61

$$\text{pH} = \text{p}K_{\text{a}} + \log\left( \frac{\lbrack\text{A}^{-}\rbrack}{\text{[HA]}} \right)$$

or, more generally,

(src-averill-1-0-ch16-s06-s02-eq05)=

Equation 16.62

$$\text{pH} = \text{p}K_{\text{a}} + \log\left( \frac{\text{[base]}}{\text{[acid]}} \right)$$

[Equation 16.61](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s02-eq04) and [Equation 16.62](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s02-eq05) are both forms of the Henderson-Hasselbalch equation[^chem-18], named after the two early-20th-century chemists who first noticed that this rearranged version of the equilibrium constant expression provides an easy way to calculate the pH of a buffer solution. In general, the validity of the Henderson-Hasselbalch equation may be limited to solutions whose concentrations are at least 100 times greater than their *K*<sub>a</sub> values.

There are three special cases where the Henderson-Hasselbalch equation is easily interpreted without the need for calculations:

1.  **\[base\] = \[acid\].** Under these conditions, \[base\]/\[acid\] = 1 in [Equation 16.62](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s02-eq05). Because log 1 = 0, pH = p*K*<sub>a</sub>, *regardless of the actual concentrations of the acid and base*. Recall from [Section 16.5 \"Acid--Base Titrations\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05) that this corresponds to the midpoint in the titration of a weak acid or a weak base.
2.  **\[base\]/\[acid\] = 10.** In [Equation 16.62](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s02-eq05), because log 10 = 1, pH = p*K*<sub>a</sub> + 1.
3.  **\[base\]/\[acid\] = 100.** In [Equation 16.62](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s02-eq05), because log 100 = 2, pH = p*K*<sub>a</sub> + 2.

Each time we increase the \[base\]/\[acid\] ratio by 10, the pH of the solution increases by 1 pH unit. Conversely, if the \[base\]/\[acid\] ratio is 0.1, then pH = p*K*<sub>a</sub> − 1. Each additional factor-of-10 decrease in the \[base\]/\[acid\] ratio causes the pH to decrease by 1 pH unit.

````````````{important} Note the Pattern

If \[base\] = \[acid\] for a buffer, then pH = p*K*<sub>a</sub>. Changing this ratio by a factor of 10 either way changes the pH by ±1 unit.

````````````

### Example 15

What is the pH of a solution that contains

1.  0.135 M HCO<sub>2</sub>H and 0.215 M HCO<sub>2</sub>Na? (The p*K*<sub>a</sub> of formic acid is 3.75.)
2.  0.0135 M HCO<sub>2</sub>H and 0.0215 M HCO<sub>2</sub>Na?
3.  0.119 M pyridine and 0.234 M pyridine hydrochloride? (The p*K*<sub>b</sub> of pyridine is 8.77.)

**Given:** concentration of acid, conjugate base, and p*K*<sub>a</sub>; concentration of base, conjugate acid, and p*K*<sub>b</sub>

**Asked for:** pH

**Strategy:**

Substitute values into either form of the Henderson-Hasselbalch equation ([Equation 16.61](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s02-eq04) or [Equation 16.62](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s02-eq05)) to calculate the pH.

**Solution:**

1.  According to the Henderson-Hasselbalch equation, the pH of a solution that contains both a weak acid and its conjugate base is pH = p*K*<sub>a</sub> + log(\[A<sup>−</sup>\]/\[HA\]). Inserting the given values into the equation,

    $$\text{pH} = 3.75 + \log\left( \frac{0.215}{0.135} \right) = 3.75 + \log\ 1.593 = 3.95$$

    This result makes sense because the \[A<sup>−</sup>\]/\[HA\] ratio is between 1 and 10, so the pH of the buffer must be between the p*K*<sub>a</sub> (3.75) and p*K*<sub>a</sub> + 1, or 4.75.

2.  This is identical to part (a), except for the concentrations of the acid and the conjugate base, which are 10 times lower. Inserting the concentrations into the Henderson-Hasselbalch equation,

    $$\text{pH} = 3.75 + \log\left( \frac{0.0215}{0.0135} \right) = 3.75 + \log\ 1.593 = 3.95$$

    This result is identical to the result in part (a), which emphasizes the point that the pH of a buffer depends *only* on the *ratio* of the concentrations of the conjugate base and the acid, *not* on the magnitude of the concentrations. Because the \[A<sup>−</sup>\]/\[HA\] ratio is the same as in part (a), the pH of the buffer must also be the same (3.95).

3.  In this case, we have a weak base, pyridine (Py), and its conjugate acid, the pyridinium ion (HPy<sup>+</sup>). We will therefore use [Equation 16.62](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s02-eq05), the more general form of the Henderson-Hasselbalch equation, in which "base" and "acid" refer to the appropriate species of the conjugate acid--base pair. We are given \[base\] = \[Py\] = 0.119 M and \[acid\] = \[HPy<sup>+</sup>\] = 0.234 M. We also are given p*K*<sub>b</sub> = 8.77 for pyridine, but we need p*K*<sub>a</sub> for the pyridinium ion. Recall from [Equation 16.23](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s02-s02-eq10) that the p*K*<sub>b</sub> of a weak base and the p*K*<sub>a</sub> of its conjugate acid are related: p*K*<sub>a</sub> + p*K*<sub>b</sub> = p*K*<sub>w</sub>. Thus p*K*<sub>a</sub> for the pyridinium ion is p*K*<sub>w</sub> − p*K*<sub>b</sub> = 14.00 − 8.77 = 5.23. Substituting this p*K*<sub>a</sub> value into the Henderson-Hasselbalch equation,

    $$\text{pH} = \text{p}K_{\text{a}} + \log\left( \frac{\lbrack\text{base}\rbrack}{\text{[acid]}} \right) = 5.23 + \log\left( \frac{0.119}{0.234} \right) = 5.23\, - 0.294 = 4.94$$

    Once again, this result makes sense: the \[B\]/\[BH<sup>+</sup>\] ratio is about 1/2, which is between 1 and 0.1, so the final pH must be between the p*K*<sub>a</sub> (5.23) and p*K*<sub>a</sub> − 1, or 4.23.

Exercise

What is the pH of a solution that contains

1.  0.333 M benzoic acid and 0.252 M sodium benzoate?
2.  0.050 M trimethylamine and 0.066 M trimethylamine hydrochloride?

The p*K*<sub>a</sub> of benzoic acid is 4.20, and the p*K*<sub>b</sub> of trimethylamine is also 4.20.

**Answer:**

1.  4.08
2.  9.68

The Henderson-Hasselbalch equation can also be used to calculate the pH of a buffer solution after adding a given amount of strong acid or strong base, as demonstrated in Example 16.

### Example 16

The buffer solution in Example 15 contained 0.135 M HCO<sub>2</sub>H and 0.215 M HCO<sub>2</sub>Na and had a pH of 3.95.

1.  What is the final pH if 5.00 mL of 1.00 M HCl are added to 100 mL of this solution?
2.  What is the final pH if 5.00 mL of 1.00 M NaOH are added?

**Given:** composition and pH of buffer; concentration and volume of added acid or base

**Asked for:** final pH

**Strategy:**

**A** Calculate the amounts of formic acid and formate present in the buffer solution using the procedure from Example 14. Then calculate the amount of acid or base added.

**B** Construct a table showing the amounts of all species after the neutralization reaction. Use the final volume of the solution to calculate the concentrations of all species. Finally, substitute the appropriate values into the Henderson-Hasselbalch equation ([Equation 16.62](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s02-eq05)) to obtain the pH.

**Solution:**

The added HCl (a strong acid) or NaOH (a strong base) will react completely with formate (a weak base) or formic acid (a weak acid), respectively, to give formic acid or formate and water. We must therefore calculate the amounts of formic acid and formate present after the neutralization reaction.

1.  **A** We begin by calculating the millimoles of formic acid and formate present in 100 mL of the initial pH 3.95 buffer:

    $$100\ \cancel{\text{mL}}\left( \frac{0.135\text{~mmol~HCO}_{2}\text{H}}{\cancel{\text{mL}}} \right) = 13.5\text{~mmol~HCO}_{2}\text{H}$$

    $$100\ \cancel{\text{mL}}\left( \frac{0.215\text{~mmol~HCO}_{2}{}^{-}}{\cancel{\text{mL}}} \right) = 21.5\text{~mmol~HCO}_{2}{}^{-}$$

    The millimoles of H<sup>+</sup> in 5.00 mL of 1.00 M HCl is as follows:

    $$5.00\ \cancel{\text{mL}}\left( \frac{1.00\text{~mmol~H}^{+}}{\cancel{\text{mL}}} \right) = 5.00\text{~mmol~H}^{+}$$

    **B** Next, we construct a table of initial amounts, changes in amounts, and final amounts:

    ````````{list-table}
    :header-rows: 2

    - - HCO<sub>2</sub><sup>−</sup>(aq) + H<sup>+</sup>(aq) → HCO<sub>2</sub>H(aq)
      - HCO<sub>2</sub><sup>−</sup>(aq) + H<sup>+</sup>(aq) → HCO<sub>2</sub>H(aq)
      - HCO<sub>2</sub><sup>−</sup>(aq) + H<sup>+</sup>(aq) → HCO<sub>2</sub>H(aq)
      - HCO<sub>2</sub><sup>−</sup>(aq) + H<sup>+</sup>(aq) → HCO<sub>2</sub>H(aq)
    - -  
      - \[HCO<sub>2</sub><sup>−</sup>\]
      - \[H<sup>+</sup>\]
      - \[HCO<sub>2</sub>H\]
    - - initial
      - 21.5 mmol
      - 5.00 mmol
      - 13.5 mmol
    - - change
      - −5.00 mmol
      - −5.00 mmol
      - +5.00 mmol
    - - final
      - 16.5 mmol
      - ∼0 mmol
      - 18.5 mmol

    ````````

    The final amount of H<sup>+</sup> in solution is given as "∼0 mmol." For the purposes of the stoichiometry calculation, this is essentially true, but remember that the point of the problem is to calculate the final \[H<sup>+</sup>\] and thus the pH. We now have all the information we need to calculate the pH. We can use either the lengthy procedure of Example 14 or the Henderson--Hasselbach equation. Because we have performed *many* equilibrium calculations in this chapter, we'll take the latter approach. The Henderson-Hasselbalch equation requires the concentrations of HCO<sub>2</sub><sup>−</sup> and HCO<sub>2</sub>H, which can be calculated using the number of millimoles (*n*) of each and the total volume (*V*<sub>T</sub>). Substituting these values into the Henderson-Hasselbalch equation,

    $$\text{pH} = \text{p}K_{\text{a}} + \log\left( \frac{\lbrack\text{HCO}_{2}{}^{-}\rbrack}{\lbrack\text{HCO}_{2}\text{H}\rbrack} \right) = \text{p}K_{\text{a}} + \log\left( \frac{n_{\text{HCO}_{2}{}^{-}}\text{/}V_{\text{f}}}{n_{\text{HCO}_{2}\text{H}}\text{/}V_{\text{f}}} \right) = \text{p}K_{\text{a}} + \log\left( \frac{n_{\text{HCO}_{2}{}^{-}}}{n_{\text{HCO}_{2}\text{H}}} \right)$$

    Because the total volume appears in both the numerator and denominator, it cancels. We therefore need to use only the ratio of the number of millimoles of the conjugate base to the number of millimoles of the weak acid. So

    $$\text{pH} = \text{p}K_{\text{a}} + \log\left( \frac{n_{\text{HCO}_{2}{}^{-}}}{n_{\text{HCO}_{2}\text{H}}} \right) = 3.75 + \log\left( \frac{16.5\text{~mmol}}{18.5\text{~mmol}} \right) = 3.75\, - 0.050 = 3.70$$

    Once again, this result makes sense on two levels. First, the addition of HCl has decreased the pH from 3.95, as expected. Second, the ratio of HCO<sub>2</sub><sup>−</sup> to HCO<sub>2</sub>H is slightly less than 1, so the pH should be between the p*K*<sub>a</sub> and p*K*<sub>a</sub> − 1.

2.  **A** The procedure for solving this part of the problem is exactly the same as that used in part (a). We have already calculated the numbers of millimoles of formic acid and formate in 100 mL of the initial pH 3.95 buffer: 13.5 mmol of HCO<sub>2</sub>H and 21.5 mmol of HCO<sub>2</sub><sup>−</sup>. The number of millimoles of OH<sup>−</sup> in 5.00 mL of 1.00 M NaOH is as follows:

    $$5.00\ \cancel{\text{mL}}\left( \frac{1.00\text{~mmol~OH}^{-}}{\cancel{\text{mL}}} \right) = 5.00\text{~mmol~OH}^{-}$$

    **B** With this information, we can construct a table of initial amounts, changes in amounts, and final amounts.

    ````````{list-table}
    :header-rows: 2

    - - HCO<sub>2</sub>H(aq) + OH<sup>−</sup>(aq) → HCO<sub>2</sub><sup>−</sup>(aq) + H<sub>2</sub>O(l)
      - HCO<sub>2</sub>H(aq) + OH<sup>−</sup>(aq) → HCO<sub>2</sub><sup>−</sup>(aq) + H<sub>2</sub>O(l)
      - HCO<sub>2</sub>H(aq) + OH<sup>−</sup>(aq) → HCO<sub>2</sub><sup>−</sup>(aq) + H<sub>2</sub>O(l)
      - HCO<sub>2</sub>H(aq) + OH<sup>−</sup>(aq) → HCO<sub>2</sub><sup>−</sup>(aq) + H<sub>2</sub>O(l)
    - -  
      - \[HCO<sub>2</sub>H\]
      - \[OH<sup>−</sup>\]
      - \[HCO<sub>2</sub><sup>−</sup>\]
    - - initial
      - 13.5 mmol
      - 5.00 mmol
      - 21.5 mmol
    - - change
      - −5.00 mmol
      - −5.00 mmol
      - +5.00 mmol
    - - final
      - 8.5 mmol
      - ∼0 mmol
      - 26.5 mmol

    ````````

    The final amount of OH<sup>−</sup> in solution is not actually zero; this is only approximately true based on the stoichiometric calculation. We can calculate the final pH by inserting the numbers of millimoles of both HCO<sub>2</sub><sup>−</sup> and HCO<sub>2</sub>H into the simplified Henderson-Hasselbalch expression used in part (a) because the volume cancels:

    $$\text{pH} = \text{p}K_{\text{a}} + \log\left( \frac{n_{\text{HCO}_{2}{}^{-}}}{n_{\text{HCO}_{2}\text{H}}} \right) = 3.75 + \log\left( \frac{26.5\text{~mmol}}{8.5\text{~mmol}} \right) = 3.75 + 0.494 = 4.24$$

    Once again, this result makes chemical sense: the pH has increased, as would be expected after adding a strong base, and the final pH is between the p*K*<sub>a</sub> and p*K*<sub>a</sub> + 1, as expected for a solution with a HCO<sub>2</sub><sup>−</sup>/HCO<sub>2</sub>H ratio between 1 and 10.

Exercise

The buffer solution from Example 15 contained 0.119 M pyridine and 0.234 M pyridine hydrochloride and had a pH of 4.94.

1.  What is the final pH if 12.0 mL of 1.5 M NaOH are added to 250 mL of this solution?
2.  What is the final pH if 12.0 mL of 1.5 M HCl are added?

**Answer:**

1.  5.30
2.  4.42

````````````{important} Note the Pattern

Only the *amounts* (in moles or millimoles) of the acidic and basic components of the buffer are needed to use the Henderson-Hasselbalch equation, *not* their concentrations.

````````````

````````````{important} Note the Pattern

The most effective buffers contain equal concentrations of an acid and its conjugate base.

````````````

The results obtained in Example 16 and its corresponding exercise demonstrate how little the pH of a well-chosen buffer solution changes despite the addition of a significant quantity of strong acid or strong base. Suppose we had added the same amount of HCl or NaOH solution to 100 mL of an *un*buffered solution at pH 3.95 (corresponding to 1.1 × 10<sup>−4</sup> M HCl). In this case, adding 5.00 mL of 1.00 M HCl would lower the final pH to 1.32 instead of 3.70, whereas adding 5.00 mL of 1.00 M NaOH would raise the final pH to 12.68 rather than 4.24. (Try verifying these values by doing the calculations yourself.) Thus the presence of a buffer significantly increases the ability of a solution to maintain an almost constant pH.

A buffer that contains approximately equal amounts of a weak acid and its conjugate base in solution is equally effective at neutralizing either added base or added acid. This is shown in [Figure 16.27 \"Distribution Curve Showing the Fraction of Acetic Acid Molecules and Acetate Ions as a Function of pH in a Solution of Acetic Acid\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s02-f01) for an acetic acid/sodium acetate buffer. Adding a given amount of strong acid shifts the system along the horizontal axis to the left, whereas adding the same amount of strong base shifts the system the same distance to the right. In either case, the change in the ratio of CH<sub>3</sub>CO<sub>2</sub><sup>−</sup> to CH<sub>3</sub>CO<sub>2</sub>H from 1:1 reduces the buffer capacity of the solution.

(src-averill-1-0-ch16-s06-s02-f01)=

Figure 16.27 Distribution Curve Showing the Fraction of Acetic Acid Molecules and Acetate Ions as a Function of pH in a Solution of Acetic Acid

![Figure 16.27 Distribution Curve Showing the Fraction of Acetic Acid Molecules and Acetate Ions as a Function of pH in a Solution of Acetic Acid](/images/section_20/bec6860cf881e57b2eda7448692d6bb4.avif)

The pH range over which the acetic acid/sodium acetate system is an effective buffer (the darker shaded region) corresponds to the region in which appreciable concentrations of both species are present (pH 3.76--5.76, corresponding to pH = p*K*<sub>a</sub> ± 1).

### The Relationship between Titrations and Buffers

There is a strong correlation between the effectiveness of a buffer solution and the titration curves discussed in [Section 16.5 \"Acid--Base Titrations\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s05). Consider the schematic titration curve of a weak acid with a strong base shown in [Figure 16.28 \"The Relationship between Titration Curves and Buffers\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s03-f01). As indicated by the labels, the region around p*K*<sub>a</sub> corresponds to the midpoint of the titration, when approximately half the weak acid has been neutralized. This portion of the titration curve corresponds to a buffer: it exhibits the smallest change in pH per increment of added strong base, as shown by the nearly horizontal nature of the curve in this region. The nearly flat portion of the curve extends only from approximately a pH value of 1 unit less than the p*K*<sub>a</sub> to approximately a pH value of 1 unit greater than the p*K*<sub>a</sub>, which is why buffer solutions usually have a pH that is within ±1 pH units of the p*K*<sub>a</sub> of the acid component of the buffer.

(src-averill-1-0-ch16-s06-s03-f01)=

Figure 16.28 The Relationship between Titration Curves and Buffers

![Figure 16.28 The Relationship between Titration Curves and Buffers](/images/section_20/46b38f2d7e1af6f283e5a4e2502d73a4.avif)

This schematic plot of pH for the titration of a weak acid with a strong base shows the nearly flat region of the titration curve around the midpoint, which corresponds to the formation of a buffer. At the lower left, the pH of the solution is determined by the equilibrium for dissociation of the weak acid; at the upper right, the pH is determined by the equilibrium for reaction of the conjugate base with water.

In the region of the titration curve at the lower left, before the midpoint, the acid--base properties of the solution are dominated by the equilibrium for dissociation of the weak acid, corresponding to *K*<sub>a</sub>. In the region of the titration curve at the upper right, after the midpoint, the acid--base properties of the solution are dominated by the equilibrium for reaction of the conjugate base of the weak acid with water, corresponding to *K*<sub>b</sub>. However, we can calculate either *K*<sub>a</sub> or *K*<sub>b</sub> from the other because they are related by *K*<sub>w</sub>.

### Blood: A Most Important Buffer

Metabolic processes produce large amounts of acids and bases, yet organisms are able to maintain an almost constant internal pH because their fluids contain buffers. This is not to say that the pH is uniform throughout all cells and tissues of a mammal. The internal pH of a red blood cell is about 7.2, but the pH of most other kinds of cells is lower, around 7.0. Even within a single cell, different compartments can have very different pH values. For example, one intracellular compartment in white blood cells has a pH of around 5.0.

Because no single buffer system can effectively maintain a constant pH value over the entire physiological range of approximately pH 5.0 to 7.4, biochemical systems use a set of buffers with overlapping ranges. The most important of these is the CO<sub>2</sub>/HCO<sub>3</sub><sup>−</sup> system, which dominates the buffering action of blood plasma.

The acid--base equilibrium in the CO<sub>2</sub>/HCO<sub>3</sub><sup>−</sup> buffer system is usually written as follows:

(src-averill-1-0-ch16-s06-s04-eq01)=

Equation 16.63

$$\left. \text{H}_{2}\text{CO}_{3}\text{(aq)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{3}{}^{-}\text{(aq)} \right.$$

with *K*<sub>a</sub> = 4.5 × 10<sup>−7</sup> and p*K*<sub>a</sub> = 6.35 at 25°C. In fact, [Equation 16.63](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s04-eq01) is a grossly oversimplified version of the CO<sub>2</sub>/HCO<sub>3</sub><sup>−</sup> system because a solution of CO<sub>2</sub> in water contains only rather small amounts of H<sub>2</sub>CO<sub>3</sub>. Thus [Equation 16.63](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s04-eq01) does not allow us to understand how blood is actually buffered, particularly at a physiological temperature of 37°C. As shown in [Equation 16.64](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s04-eq02), CO<sub>2</sub> is in equilibrium with H<sub>2</sub>CO<sub>3</sub>, but the equilibrium lies far to the left, with an H<sub>2</sub>CO<sub>3</sub>/CO<sub>2</sub> ratio less than 0.01 under most conditions:

(src-averill-1-0-ch16-s06-s04-eq02)=

Equation 16.64

$$\left. \text{CO}_{2}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{H}_{2}\text{CO}_{3}\text{(aq)} \right.$$

with *K*′ = 4.0 × 10<sup>−3</sup> at 37°C. The true p*K*<sub>a</sub> of carbonic acid at 37°C is therefore 3.70, not 6.35, corresponding to a *K*<sub>a</sub> of 2.0 × 10<sup>−4</sup>, which makes it a much stronger acid than [Equation 16.63](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s04-eq01) suggests. Adding [Equation 16.63](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s04-eq01) and [Equation 16.64](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s04-eq02) and canceling H<sub>2</sub>CO<sub>3</sub> from both sides give the following overall equation for the reaction of CO<sub>2</sub> with water to give a proton and the bicarbonate ion:

(src-averill-1-0-ch16-s06-s04-eq03)=

Equation 16.65

$$\begin{array}{rc}
\left. \text{CO}_{2}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\cancel{\text{H}_{2}\text{CO}_{3}\text{(aq)}} \right. & {K' = 4.0 \times 10^{- 3}\ (\text{37°C})} \\
\left. \cancel{\text{H}_{2}\text{CO}_{3}\text{(aq)}}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{3}{}^{-}\text{(aq)} \right. & {K_{\text{a}} = 2.0 \times 10^{- 4}\ (\text{37°C}} \\
\left. \text{CO}_{2}\text{(aq)} + \text{H}_{2}\text{O(l)}\rightleftharpoons\text{H}^{+}\text{(aq)} + \text{HCO}_{3}{}^{-}\text{(aq)} \right. & {K = 8.0 \times 10^{- 7}\ (\text{37°C)}}
\end{array}$$

The *K* value for the reaction in [Equation 16.65](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s04-eq03) is the product of the *true* ionization constant for carbonic acid (*K*<sub>a</sub>) and the equilibrium constant (*K*) for the reaction of CO<sub>2</sub>(aq) with water to give carbonic acid. The equilibrium equation for the reaction of CO<sub>2</sub> with water to give bicarbonate and a proton is therefore

(src-averill-1-0-ch16-s06-s04-eq04)=

Equation 16.66

$$K = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{HCO}_{3}{}^{-}\rbrack}{\lbrack\text{CO}_{2}\rbrack} = 8.0 \times 10^{- 7}$$

The presence of a gas in the equilibrium constant expression for a buffer is unusual. According to Henry's law, $\lbrack\text{CO}_{2}\rbrack = kP_{\text{CO}_{2}}\text{,}$ where *k* is the Henry's law constant for CO<sub>2</sub>, which is 3.0 × 10<sup>−5</sup> M/mmHg at 37°C. (For more information about Henry's law, see [Chapter 13 \"Solutions\"](/chapters/ch-13-solutions.md#src-averill-1-0-ch13), [Section 13.4 \"Effects of Temperature and Pressure on Solubility\"](/chapters/ch-13-solutions.md#src-averill-1-0-ch13-s04).) Substituting this expression for \[CO<sub>2</sub>\] in [Equation 16.66](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s04-eq04),

Equation 16.67

$$K = \frac{\lbrack\text{H}^{+}\rbrack\lbrack\text{HCO}_{3}{}^{-}\rbrack}{(3.0 \times 10^{- 5}\text{~M/mmHg})\left( P_{\text{CO}_{2}} \right)}$$

where $P_{\text{CO}_{2}}$ is in mmHg. Taking the negative logarithm of both sides and rearranging,

(src-averill-1-0-ch16-s06-s04-eq06)=

Equation 16.68

$$\text{pH} = 6.10 + \log\left( \frac{\lbrack\text{HCO}_{3}{}^{-}\rbrack}{(3.0 \times 10^{- 5}\text{~M/mm~Hg})\left( P_{\text{CO}_{2}} \right)} \right)$$

Thus the pH of the solution depends on both the CO<sub>2</sub> pressure over the solution and \[HCO<sub>3</sub><sup>−</sup>\]. [Figure 16.29 \"Buffering in Blood: pH versus \[HCO\"](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s04-f01) plots the relationship between pH and \[HCO<sub>3</sub><sup>−</sup>\] under physiological conditions for several different values of $P_{\text{CO}_{2}}\text{,}$ with normal pH and \[HCO<sub>3</sub><sup>−</sup>\] values indicated by the dashed lines.

(src-averill-1-0-ch16-s06-s04-f01)=

Figure 16.29 Buffering in Blood: pH versus \[HCO<sub>3</sub><sup>−</sup>\] Curves for Buffers with Different Values of $P_{\text{CO}_{2}}$

![Figure 16.29 Buffering in Blood: pH versus \[HCO 3 − \] Curves for Buffers with Different Values of P CO 2](/images/section_20/bf32c2157f7a9bce626717bd607a1244.avif)

Only those combinations of pH and \[HCO<sub>3</sub><sup>−</sup>\] that lie on a given line are allowed for the particular value of $P_{\text{CO}_{2}}$ indicated. Normal values of blood plasma pH and \[HCO<sub>3</sub><sup>−</sup>\] are indicated by dashed lines.

According to [Equation 16.65](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s04-eq03), adding a strong acid to the CO<sub>2</sub>/HCO<sub>3</sub><sup>−</sup> system causes \[HCO<sub>3</sub><sup>−</sup>\] to decrease as HCO<sub>3</sub><sup>−</sup> is converted to CO<sub>2</sub>. Excess CO<sub>2</sub> is released in the lungs and exhaled into the atmosphere, however, so there is essentially no change in $P_{\text{CO}_{2}}\text{.}$ Because the change in $\lbrack\text{HCO}_{\text{3}}{}^{-}\rbrack\text{/}P_{\text{CO}_{2}}$ is small, [Equation 16.68](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s04-eq06) predicts that the change in pH will also be rather small. Conversely, if a strong base is added, the OH<sup>−</sup> reacts with CO<sub>2</sub> to form \[HCO<sub>3</sub><sup>−</sup>\], but CO<sub>2</sub> is replenished by the body, again limiting the change in both $\lbrack\text{HCO}_{\text{3}}{}^{-}\rbrack\text{/}P_{\text{CO}_{2}}$ and pH. The CO<sub>2</sub>/HCO<sub>3</sub><sup>−</sup> buffer system is an example of an *open* system, in which the total concentration of the components of the buffer change to keep the pH at a nearly constant value.

If a passenger steps out of an airplane in Denver, Colorado, for example, the lower $P_{\text{CO}_{2}}$ at higher elevations (typically 31 mmHg at an elevation of 2000 m versus 40 mmHg at sea level) causes a shift to a new pH and \[HCO<sub>3</sub><sup>−</sup>\]. The increase in pH and decrease in \[HCO<sub>3</sub><sup>−</sup>\] in response to the decrease in $P_{\text{CO}_{2}}$ are responsible for the general malaise that many people experience at high altitudes. If their blood pH does not adjust rapidly, the condition can develop into the life-threatening phenomenon known as altitude sickness.

````````````{important} Summary

**Buffers** are solutions that resist a change in pH after adding an acid or a base. Buffers contain a weak acid (HA) and its conjugate weak base (A<sup>−</sup>). Adding a strong electrolyte that contains one ion in common with a reaction system that is at equilibrium shifts the equilibrium in such a way as to reduce the concentration of the common ion. The shift in equilibrium is called the **common ion effect**. Buffers are characterized by their pH range and buffer capacity. The useful pH range of a buffer depends strongly on the chemical properties of the conjugate weak acid--base pair used to prepare the buffer (the *K*<sub>a</sub> or *K*<sub>b</sub>), whereas its **buffer capacity** depends solely on the concentrations of the species in the solution. The pH of a buffer can be calculated using the **Henderson-Hasselbalch equation**, which is valid for solutions whose concentrations are at least 100 times greater than their *K*<sub>a</sub> values. Because no single buffer system can effectively maintain a constant pH value over the physiological range of approximately 5 to 7.4, biochemical systems use a set of buffers with overlapping ranges. The most important of these is the CO<sub>2</sub>/HCO<sub>3</sub><sup>−</sup> system, which dominates the buffering action of blood plasma.

````````````

````````````{important} Key Equations

**Henderson-Hasselbalch equation**

[Equation 16.61](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s02-eq04): $\text{pH} = \text{p}K_{\text{a}}\, + \log\left( \frac{\lbrack\text{A}^{-}\rbrack}{\text{[HA]}} \right)$

[Equation 16.62](/chapters/ch-16-aqueous-acid-base-equilibriums.md#src-averill-1-0-ch16-s06-s02-eq05): $\text{pH} = \text{p}K_{\text{a}}\, + \log\left( \frac{\text{[base]}}{\text{[acid]}} \right)$

````````````

````````````{important} Key Takeaway

- The common ion effect allows solutions to act as buffers, whose pH can be calculated using the Henderson-Hasselbalch equation.

````````````

### Conceptual Problems

1.  Explain why buffers are crucial for the proper functioning of biological systems.

2.  What is the role of a buffer in chemistry and biology? Is it correct to say that buffers prevent a change in \[H<sub>3</sub>O<sup>+</sup>\]? Explain your reasoning.

3.  Explain why the most effective buffers are those that contain approximately equal amounts of the weak acid and its conjugate base.

4.  Which region of the titration curve of a weak acid or a weak base corresponds to the region of the smallest change in pH per amount of added strong acid or strong base?

5.  If you were given a solution of sodium acetate, describe two ways you could convert the solution to a buffer.

6.  Why are buffers usually used only within approximately one pH unit of the p*K*<sub>a</sub> or p*K*<sub>b</sub> of the parent weak acid or base?

7.  The titration curve for a monoprotic acid can be divided into four regions: the starting point, the region around the midpoint of the titration, the equivalence point, and the region after the equivalence point. For which region would you use each approach to describe the behavior of the solution?

    1.  a buffer
    2.  a solution of a salt of a weak base
    3.  a solution of a weak acid
    4.  diluting a strong base

8.  Which of the following will produce a buffer solution? Explain your reasoning in each case.

    1.  mixing 100 mL of 0.1 M HCl and 100 mL of 0.1 M sodium fluoride
    2.  mixing 50 mL of 0.1 M HCl and 100 mL of 0.1 M sodium fluoride
    3.  mixing 100 mL of 0.1 M hydrofluoric acid and 100 mL of 0.1 M HCl
    4.  mixing 100 mL of 0.1 M hydrofluoric acid and 50 mL of 0.1 M NaOH
    5.  mixing 100 mL of 0.1 M sodium fluoride and 50 mL of 0.1 M NaOH.

9.  Which of the following will produce a buffer solution? Explain your reasoning in each case.

    1.  mixing 100 mL of 0.1 M HCl and 100 mL of 0.1 M sodium acetate
    2.  mixing 50 mL of 0.1 M HCl and 100 mL of 0.1 M sodium acetate
    3.  mixing 100 mL of 0.1 M acetic acid and 100 mL of 0.1 M NaOH
    4.  mixing 100 mL of 0.1 M acetic acid and 50 mL of 0.1 M NaOH
    5.  mixing 100 mL of 0.1 M sodium acetate and 50 mL of 0.1 M acetic acid

10. Use the definition of *K*<sub>b</sub> for a weak base to derive the following expression, which is analogous to the Henderson-Hasselbalch equation but for a weak base (B) rather than a weak acid (HA):

    $$\text{pOH} = \text{p}K_{\text{b}} - \log\left( \frac{\text{[base]}}{\text{[acid]}} \right)$$

11. Why do biological systems use overlapping buffer systems to maintain a constant pH?

12. The CO<sub>2</sub>/HCO<sub>3</sub><sup>−</sup> buffer system of blood has an effective p*K*<sub>a</sub> of approximately 6.1, yet the normal pH of blood is 7.4. Why is CO<sub>2</sub>/HCO<sub>3</sub><sup>−</sup> an effective buffer when the p*K*<sub>a</sub> is more than 1 unit below the pH of blood? What happens to the pH of blood when the CO<sub>2</sub> pressure increases? when the O<sub>2</sub> pressure increases?

13. Carbon dioxide produced during respiration is converted to carbonic acid (H<sub>2</sub>CO<sub>3</sub>). The p*K*<sub>a1</sub> of carbonic acid is 6.35, and its p*K*<sub>a2</sub> is 10.33. Write the equations corresponding to each p*K* value and predict the equilibrium position for each reaction.

### Answer

1.  
2.  
3.  
4.  
5.  
6.  
7.  
8.  
9.  1.  Not a buffer; the HCl completely neutralizes the sodium acetate to give acetic acid and NaCl(aq).
    2.  Buffer; the HCl neutralizes only half of the sodium acetate to give a solution containing equal amounts of acetic acid and sodium acetate.
    3.  Not a buffer; the NaOH completely neutralizes the acetic acid to give sodium acetate.
    4.  Buffer; the NaOH neutralizes only half of the acetic acid to give a solution containing equal amounts of acetic acid and sodium acetate.
    5.  Buffer; the solution will contain a 2:1 ratio of sodium acetate and acetic acid.
10. 
11. 
12. 
13. 

### Numerical Problems

1.  Benzenesulfonic acid (p*K*<sub>a</sub> = 0.70) is synthesized by treating benzene with concentrated sulfuric acid. Calculate the following:

    1.  the pH of a 0.286 M solution of benzenesulfonic acid
    2.  the pH after adding enough sodium benzenesulfonate to give a final benzenesulfonate concentration of 0.100 M

2.  Phenol has a p*K*<sub>a</sub> of 9.99. Calculate the following:

    1.  the pH of a 0.195 M solution
    2.  the percent increase in the concentration of phenol after adding enough solid sodium phenoxide (the sodium salt of the conjugate base) to give a total phenoxide concentration of 0.100 M

3.  Salicylic acid is used in the synthesis of acetylsalicylic acid, or aspirin. One gram dissolves in 460 mL of water to create a saturated solution with a pH of 2.40.

    1.  What is the *K*<sub>a</sub> of salicylic acid?
    2.  What is the final pH of a saturated solution that is also 0.238 M in sodium salicylate?
    3.  What is the final pH if 10.00 mL of 0.100 M HCl are added to 150.0 mL of the buffered solution?
    4.  What is the final pH if 10.00 mL of 0.100 M NaOH are added to 150.0 mL of the buffered solution?

    ![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/c5800c9cb38c6225f3c38bdd3dc8664f.avif)

4.  An intermediate used in the synthesis of perfumes is valeric acid, also called pentanoic acid. The p*K*<sub>a</sub> of pentanoic acid is 4.84 at 25°C.

    1.  What is the pH of a 0.259 M solution of pentanoic acid?
    2.  Sodium pentanoate is added to make a buffered solution. What is the pH of the solution if it is 0.210 M in sodium pentanoate?
    3.  What is the final pH if 8.00 mL of 0.100 M HCl are added to 75.0 mL of the buffered solution?
    4.  What is the final pH if 8.00 mL of 0.100 M NaOH are added to 75.0 mL of the buffered solution?

### Answer

1.  
2.  
3.  1.  1.35 × 10<sup>−3</sup>
    2.  4.03
    3.  3.88
    4.  4.30
4.  

## 16.7 End-of-Chapter Material

(review-16-practice)=
### Application Problems

*Problems marked with a ♦ involve multiple concepts.*

1.  The analytical concentration of lactic acid in blood is generally less than 1.2 × 10<sup>−3</sup> M, corresponding to the sum of \[lactate\] and \[lactic acid\]. During strenuous exercise, however, oxygen in the muscle tissue is depleted, and overproduction of lactic acid occurs. This leads to a condition known as lactic acidosis, which is characterized by elevated blood lactic acid levels (approximately 5.0 × 10<sup>−3</sup> M). The p*K*<sub>a</sub> of lactic acid is 3.86.

    1.  What is the actual lactic acid concentration under normal physiological conditions?
    2.  What is the actual lactic acid concentration during lactic acidosis?

2.  When the internal temperature of a human reaches 105°F, immediate steps must be taken to prevent the person from having convulsions. At this temperature, *K*<sub>w</sub> is approximately 2.94 × 10<sup>−14</sup>.

    1.  Calculate the p*K*<sub>w</sub> and the pH and pOH of a neutral solution at 105°F.
    2.  Is the pH greater than or less than that calculated in Exercise 1 for a neutral solution at a normal body temperature of 98.6°F?

3.  ♦ The compound diphenhydramine (DPH) is the active ingredient in a number of over-the-counter antihistamine medications used to treat the runny nose and watery eyes associated with hay fever and other allergies. DPH is a derivative of trimethylamine (one methyl group is replaced by a more complex organic "arm" containing two phenyl rings):

    ![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/0eb73de990afa60a395ca5a3608409e4.avif)

    The compound is sold as the water-soluble hydrochloride salt (DPH<sup>+</sup>Cl<sup>−</sup>). A tablet of diphenhydramine hydrochloride contains 25.0 mg of the active ingredient. Calculate the pH of the solution if two tablets are dissolved in 100 mL of water. The p*K*<sub>b</sub> of diphenhydramine is 5.47, and the formula mass of diphenhydramine hydrochloride is 291.81 amu.

4.  ♦ Epinephrine, a secondary amine, is used to counter allergic reactions as well as to bring patients out of anesthesia and cardiac arrest. The p*K*<sub>b</sub> of epinephrine is 4.31. What is the percent ionization in a 0.280 M solution? What is the percent ionization after enough solid epinephrine hydrochloride is added to make the final epinephrineH<sup>+</sup> concentration 0.982 M? What is the final pH of the solution?

    ![Chemical illustration from Chapter 16: Aqueous Acid--Base Equilibriums](/images/section_20/97c7f2ba169a852bff27a446c90253c1.avif)

5.  ♦ Fluoroacetic acid is a poison that has been used by ranchers in the western United States. The ranchers place the poison in the carcasses of dead animals to kill coyotes that feed on them; unfortunately, however, eagles and hawks are also killed in the process. How many milliliters of 0.0953 M Ca(OH)<sub>2</sub> are needed to completely neutralize 50.0 mL of 0.262 M fluoroacetic acid solution (p*K*<sub>a</sub> = 2.59)? What is the initial pH of the solution? What is the pH of the solution at the equivalence point?

6.  Accidental ingestion of aspirin (acetylsalicylic acid) is probably the most common cause of childhood poisoning. Initially, salicylates stimulate the portion of the brain that controls breathing, resulting in hyperventilation (excessively intense breathing that lowers the $P_{\text{CO}_{2}}$ in the lungs). Subsequently, a potentially serious rebound effect occurs, as the salicylates are converted to a weak acid, salicylic acid, in the body. Starting with the normal values of $P_{\text{CO}_{2}}$ = 40 mmHg, pH = 7.40, and \[HCO<sub>3</sub><sup>−</sup>\] = 24 nM, show what happens during the initial phase of respiratory stimulation and the subsequent phase of acid production. Why is the rebound effect dangerous?

7.  Emphysema is a disease that reduces the efficiency of breathing. As a result, less CO<sub>2</sub> is exchanged with the atmosphere. What effect will this have on blood pH, $P_{\text{CO}_{2}}\text{,}$ and \[HCO<sub>3</sub><sup>−</sup>\]?

### Answer

1.  

2.  

3.  

4.  

5.  68.7 mL; 1.60; 7.85

6.  

7.  

[^chem-1]: Substances that can behave as either an acid or a base in a chemical reaction, depending on the nature of the other reactant(s).

[^chem-2]: An equilibrium constant for the autoionization of water, $2\text{H}_{2}\text{O(l)}$ ⇌ $\text{H}_{3}\text{O}^{+}\text{(aq)}$ + $\text{OH}^{-}\text{(aq),}$ in which the concentration of water is treated as a constant: $K_{\text{w}}$ = $\left\lbrack {\text{H}_{3}\text{O}^{+}} \right\rbrack\left\lbrack \text{OH}^{-} \right\rbrack$ = $1.006 \times 10^{- 14}\text{.}$

[^chem-3]: An acid and a base that differ by only one hydrogen ion.

[^chem-4]: An equilibrium constant for the ionization (dissociation) of a weak acid (HA) with water, $\text{HA(aq)}$ + $\text{H}_{2}\text{O(l)}$ ⇌ $\text{H}_{3}\text{O(aq)}$ + $\text{A}^{-}\text{(aq),}$ in which the concentration of water is treated as a constant: $K_{\text{a}}$ = $\left\lbrack {\text{H}_{3}\text{O}^{+}} \right\rbrack\left\lbrack \text{A}^{-} \right\rbrack\text{/}\left\lbrack \text{HA} \right\rbrack\text{.}$

[^chem-5]: Like all equilibrium constants, acid--base ionization constants are actually measured in terms of the *activities* of H<sup>+</sup> or OH<sup>−</sup>, thus making them unitless.

[^chem-6]: An equilibrium constant for the reaction of a weak base (B) with water, $\text{B(aq)}$ + $\text{H}_{2}\text{O(l)}$ ⇌ $\text{BH}^{+}\text{(aq)}$ + $\text{OH}^{-}\text{(aq),}$ in which the concentration of water is treated as a constant: $$K_{\text{b}}$$ = $$\left\lbrack \text{BH}^{+} \right\rbrack\left\lbrack \text{OH}^{-} \right\rbrack\text{/}\left\lbrack \text{B} \right\rbrack\text{.}$$

[^chem-7]: Recall from [Chapter 4 \"Reactions in Aqueous Solution\"](/chapters/ch-04-reactions-in-aqueous-solution.md#src-averill-1-0-ch04) that the acidic proton in virtually all oxoacids is bonded to one of the oxygen atoms of the oxoanion. Thus nitric acid should properly be written as HONO<sub>2</sub>. Unfortunately, however, the formulas of oxoacids are almost always written with hydrogen on the left and oxygen on the right, giving HNO<sub>3</sub> instead.

[^chem-8]: The phenomenon that makes $\text{H}_{3}\text{O}^{+}$ the strongest acid that can exist in water. Any species that is a stronger acid than $\text{H}_{3}\text{O}^{+}$ is leveled to the strength of $\text{H}_{3}\text{O}^{+}$ in aqueous solution.

[^chem-9]: A chemical reaction in which a salt reacts with water to yield an acidic or a basic solution.

[^chem-10]: A plot of the pH of the solution being titrated versus the amount of acid or base (of known concentration) added.

[^chem-11]: The point in a titration where a stoichiometric amount of the titrant has been added.

[^chem-12]: The point in an acid--base titration at which exactly enough acid (or base) has been added to neutralize one-half of the base (or the acid) originally present: $\left\lbrack \text{HA} \right\rbrack = \left\lbrack \text{A}^{-} \right\rbrack\text{.}$

[^chem-13]: Oxalate salts are toxic for two reasons. First, oxalate salts of divalent cations such as Ca<sup>2+</sup> are insoluble at neutral pH but soluble at low pH, as we shall see in [Chapter 17 \"Solubility and Complexation Equilibriums\"](/chapters/ch-17-solubility-and-complexation-eq.md#src-averill-1-0-ch17). As a result, calcium oxalate dissolves in the dilute acid of the stomach, allowing oxalate to be absorbed and transported into cells, where it can react with calcium to form tiny calcium oxalate crystals that damage tissues. Second, oxalate forms stable complexes with metal ions, which can alter the distribution of metal ions in biological fluids.

[^chem-14]: A compound added in small amounts to an acid--base titration to signal the equivalence point by changing color.

[^chem-15]: Solutions that maintain a relatively constant pH when an acid or a base is added.

[^chem-16]: The shift in equilibrium that results when a strong electrolyte containing one ion in common with a reaction system that is at equilibrium is added to the system.

[^chem-17]: The amount of strong acid or strong base that a buffer solution can absorb before the pH changes dramatically.

[^chem-18]: A rearranged version of the equilibrium constant expression that provides a direct way to calculate the pH of a buffer solution: pH = $\text{p}K_{\text{a}}$ + log(\[base\]/\[acid\]).

(worked-16)=
## Comparing acidities

**Quick reference** — In dilute aqueous solutions, $\mathrm{pH}\approx-\log_{10}([\mathrm{H_3O^+}]/1\,\mathrm{M})$.

```{admonition} Worked example
**Problem** — How do hydronium concentrations compare at pH 3 and pH 5?

**Strategy** — Convert each pH to a power of ten before taking the ratio.

**Solution** — The ratio is $10^{-3}/10^{-5}=100$. The pH 3 solution has the greater concentration.

**Check** — Two one-unit decreases each multiply concentration by ten.
```

```{warning} Common mistake
The pH scale runs in the opposite direction from hydronium concentration. A lower pH means more hydronium.
```

**Explore further** — See [acids and bases](https://quadriviumpress.com/generalOrganicBiologicalChemistry/ch-10-acids-and-bases/) in *Introduction to Chemistry: General, Organic, and Biological*.

(check-16)=
## Before you move on

Which species in a buffer consumes added acid?

Next · [Chapter 17 Solubility and Complexation Equilibriums](ch-17-solubility-and-complexation-eq.md)
