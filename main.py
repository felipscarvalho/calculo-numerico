# Execução principal do trabalho de Cálculo Numérico.

from pathlib import Path

from graficos import gerar_graficos
from relatorio_resultados import exportar_resultados


# Calcula os resultados e gera todos os arquivos do trabalho.
def executar(diretorio_resultados: Path = Path("resultados")) -> list[Path]:
    tabela, caminho_csv, caminho_resumo = exportar_resultados(diretorio_resultados)
    caminhos_graficos = gerar_graficos(diretorio_resultados)

    print("\nTabela comparativa de distâncias:\n")
    print(tabela.to_string(index=False, float_format=lambda valor: f"{valor:.6f}"))
    print(f"\nResultados salvos em: {diretorio_resultados.resolve()}")

    return [caminho_csv, caminho_resumo, *caminhos_graficos]


if __name__ == "__main__":
    executar()
