---- Média e Mediana por combustível e bandeira --------------------
SELECT 
    Produto, 
    Bandeira, 
    ROUND(AVG("Valor de Venda"), 2) AS Preco_Medio,
    ROUND(MEDIAN("Valor de Venda"), 2) AS Preco_Mediano,
    COUNT(*) AS Qtd_Postos
FROM df
GROUP BY ALL
ORDER BY Produto, Preco_Medio DESC;