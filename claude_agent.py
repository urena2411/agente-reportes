import pandas as pd

def generar_reporte(df: pd.DataFrame) -> str:

    # Calcular algunas métricas básicas para el reporte simulado
    mejor_roas = df.loc[df['ROAS'].idxmax(), 'Campaña']
    peor_roas = df.loc[df['ROAS'].idxmin(), 'Campaña']
    mejor_ctr = df.loc[df['CTR%'].idxmax(), 'Campaña']
    total_gasto = df['Gasto (USD)'].sum()
    total_conversiones = df['Conversiones'].sum()

    reporte = f"""
## 📊 Reporte Ejecutivo de Marketing Digital

### Resumen General
Se analizaron {len(df)} campañas con un gasto total de **${total_gasto} USD** y **{total_conversiones} conversiones** en el período.

### ✅ Mejores Campañas
- **{mejor_roas}** lidera en ROAS con {df.loc[df['ROAS'].idxmax(), 'ROAS']} — excelente retorno por cada dólar invertido.
- **{mejor_ctr}** tiene el mejor CTR% con {df.loc[df['CTR%'].idxmax(), 'CTR%']:.2%} — alta relevancia para la audiencia.

### ⚠️ Campañas a Mejorar
- **{peor_roas}** tiene el ROAS más bajo ({df.loc[df['ROAS'].idxmin(), 'ROAS']}) — revisar segmentación y creatividades.

### 💡 Recomendaciones
1. Aumentar presupuesto en {mejor_roas} dado su alto retorno.
2. Pausar o rediseñar {peor_roas} — el retorno no justifica el gasto actual.
3. Replicar la estrategia de {mejor_ctr} en otras campañas para mejorar el CTR general.

### Conclusión
El portafolio de campañas muestra rendimiento mixto. Concentrar inversión en las campañas de mayor ROAS puede mejorar significativamente los resultados generales.

---
*⚠️ Reporte generado en modo simulado. Conectá la API de Claude para análisis con IA real.*
"""
    return reporte