import pandas as pd
import numpy as np

df["score"] = np.where(df["compras"] >= 1000, "Oro",
              np.where(df["compras"] >= 500,  "Plata",
              np.where(df["compras"] >= 100,  "Bronce",
                                              "Básico")))