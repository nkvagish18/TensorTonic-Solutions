import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    combination = math.comb(n,k)
    pmf = combination * (p**k)*((1-p)**(n-k))
    cdf = 0
    for i in range(k+1):
        combination = math.comb(n,i)
        probability = combination * (p**i)*((1-p)**(n-i))
        cdf += probability
    return {"pmf":float(pmf),"cdf":float(cdf)}