/*
 * arnes.c : arnes de linea de comandos sobre la cabecera publica del motor DBC3
 * (dbc3_motor_reconstructed.h, sin modificar). Fase 0 del detector de fallas (H1).
 *
 * uso: arnes <pesos.bin> <entrada.bin> <reset.bin> <salida.bin>
 *   pesos.bin   : DBC3_PARAM_COUNT float32, en el orden de la estructura DBC3_Weights
 *   entrada.bin : T x DBC3_DIN float32
 *   reset.bin   : T bytes; 1 = reiniciar el estado antes de ese paso
 *   salida.bin  : T x (DBC3_DOUT + DBC3_HM) float32 = logits y estado tras el paso
 * codigos de salida: 0 bien; 2 uso; 3 tamanos; 4 pesos no finitos; 5 el paso devolvio error; 6 E/S
 */
#include "dbc3_motor_reconstructed.h"

#include <stdio.h>
#include <stdlib.h>

static long tamano(FILE *f) {
    long n;
    if (fseek(f, 0L, SEEK_END) != 0) {
        return -1L;
    }
    n = ftell(f);
    if (fseek(f, 0L, SEEK_SET) != 0) {
        return -1L;
    }
    return n;
}

int main(int argc, char **argv) {
    static DBC3_Weights pesos;
    DBC3_State estado;
    DBC3_Result res;
    FILE *fp = NULL, *fe = NULL, *fr = NULL, *fs = NULL;
    float *entrada = NULL;
    unsigned char *reset = NULL;
    long np_bytes, ne_bytes, nr_bytes, pasos, t;

    if (argc != 5) {
        fprintf(stderr, "uso: %s pesos.bin entrada.bin reset.bin salida.bin\n", argv[0]);
        return 2;
    }
    if (sizeof(DBC3_Weights) != (size_t)DBC3_PARAM_COUNT * sizeof(float)) {
        fprintf(stderr, "ERROR la estructura de pesos mide %lu bytes y no %lu\n",
                (unsigned long)sizeof(DBC3_Weights),
                (unsigned long)((size_t)DBC3_PARAM_COUNT * sizeof(float)));
        return 3;
    }
    fp = fopen(argv[1], "rb");
    fe = fopen(argv[2], "rb");
    fr = fopen(argv[3], "rb");
    if (fp == NULL || fe == NULL || fr == NULL) {
        fprintf(stderr, "ERROR no se pudo abrir una entrada\n");
        return 6;
    }
    np_bytes = tamano(fp);
    ne_bytes = tamano(fe);
    nr_bytes = tamano(fr);
    if (np_bytes != (long)sizeof(DBC3_Weights)) {
        fprintf(stderr, "ERROR pesos.bin mide %ld bytes y no %lu\n", np_bytes,
                (unsigned long)sizeof(DBC3_Weights));
        return 3;
    }
    if (ne_bytes <= 0 || ne_bytes % (long)(DBC3_DIN * sizeof(float)) != 0) {
        fprintf(stderr, "ERROR entrada.bin mide %ld bytes\n", ne_bytes);
        return 3;
    }
    pasos = ne_bytes / (long)(DBC3_DIN * sizeof(float));
    if (nr_bytes != pasos) {
        fprintf(stderr, "ERROR reset.bin mide %ld bytes y hay %ld pasos\n", nr_bytes, pasos);
        return 3;
    }
    if (fread(&pesos, 1, sizeof(pesos), fp) != sizeof(pesos)) {
        return 6;
    }
    if (dbc3_validate_weights(&pesos) != DBC3_OK) {
        fprintf(stderr, "ERROR pesos no finitos\n");
        return 4;
    }
    entrada = (float *)malloc((size_t)ne_bytes);
    reset = (unsigned char *)malloc((size_t)pasos);
    if (entrada == NULL || reset == NULL) {
        return 6;
    }
    if (fread(entrada, 1, (size_t)ne_bytes, fe) != (size_t)ne_bytes) {
        return 6;
    }
    if (fread(reset, 1, (size_t)pasos, fr) != (size_t)pasos) {
        return 6;
    }
    fs = fopen(argv[4], "wb");
    if (fs == NULL) {
        return 6;
    }
    dbc3_state_reset(&estado);
    for (t = 0; t < pasos; ++t) {
        DBC3_Status st;
        if (reset[t] != 0) {
            dbc3_state_reset(&estado);
        }
        st = dbc3_step(&pesos, &estado, &entrada[t * DBC3_DIN], &res);
        if (st != DBC3_OK) {
            fprintf(stderr, "ERROR dbc3_step devolvio %d en el paso %ld\n", (int)st, t);
            return 5;
        }
        if (fwrite(res.logits, sizeof(float), DBC3_DOUT, fs) != (size_t)DBC3_DOUT) {
            return 6;
        }
        if (fwrite(estado.hm, sizeof(float), DBC3_HM, fs) != (size_t)DBC3_HM) {
            return 6;
        }
    }
    if (fclose(fs) != 0) {
        return 6;
    }
    fclose(fp);
    fclose(fe);
    fclose(fr);
    free(entrada);
    free(reset);
    printf("OK pasos=%ld din=%d dout=%d hm=%d params=%d\n", pasos, DBC3_DIN, DBC3_DOUT,
           DBC3_HM, DBC3_PARAM_COUNT);
    return 0;
}
