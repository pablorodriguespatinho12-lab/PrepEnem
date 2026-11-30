// "Letra D" confunde com a letra da equação (regra 13 do Pablo): na tela sai "Alternativa D".
// Troca só na saída, então vale para as explicações já gravadas no banco.
export const respostaPorExtenso = (t: string): string => t.replace(/\bLetra(?=\s+[A-E](?![A-Za-zÀ-ú]))/g, 'Alternativa');
