/**
 * Alcohol Calculator - JavaScript port of the Python alcohol calculator
 * Calculates the amount of alcohol and water needed to dilute 96% alcohol to 70% alcohol
 */

// Constants
const ALCOHOL_PERCENTAGE_TARGET = 70;
const ALCOHOL_PERCENTAGE_INITIAL = 96;
const DENSITY_DIFF = ALCOHOL_PERCENTAGE_TARGET / ALCOHOL_PERCENTAGE_INITIAL;
const ALCOHOL_DENSITY = 0.8; // g/ml
const WATER_DENSITY = 1.0; // g/ml

class Converter {
    constructor(density) {
        this.density = density;
    }

    convertMassToVolume(mass) {
        if (this.density === 0) {
            throw new Error("Density cannot be zero");
        }
        if (mass == null) {
            throw new Error("The mass should not be null");
        }
        return mass / this.density;
    }

    convertVolumeToMass(volume) {
        return volume * this.density;
    }
}

const AlcoholConverter = new Converter(ALCOHOL_DENSITY);
const WaterConverter = new Converter(WATER_DENSITY);

/**
 * Calculate how much alcohol of 96 percent is needed to obtain the desired volume of 70 percent alcohol
 */
function dilutionFormulaFromFinalToInitial(mlAlcohol70, densityDiff) {
    return mlAlcohol70 * densityDiff;
}

/**
 * Convert the volume of 70% alcohol to grams
 */
function alcohol70PercentToGrams(volume) {
    const waterAmountGrams = volume * 0.3 * 1; // 30% of water and a density of 1 g/ml
    const alcoholAmountGrams = volume * 0.7 * 0.8; // 70% of alcohol and a density of 0.8 g/ml
    return waterAmountGrams + alcoholAmountGrams;
}

/**
 * Calculate how much g of water are needed from alcohol grams
 */
function calculateFromAlcoholGrams(alcoholGrams, densityDiff) {
    const alcoholMl = AlcoholConverter.convertMassToVolume(alcoholGrams);
    const totalAlcoholMl = alcoholMl / densityDiff;
    const waterMl = totalAlcoholMl * (1 - densityDiff);
    const waterG = WaterConverter.convertVolumeToMass(waterMl);
    return waterG;
}

/**
 * Calculate how much g of water are needed from alcohol ml
 */
function calculateFromAlcoholMl(alcoholMl, densityDiff) {
    const totalAlcoholMl = alcoholMl / densityDiff;
    const waterMl = totalAlcoholMl * (1 - densityDiff);
    const waterG = WaterConverter.convertVolumeToMass(waterMl);
    return waterG;
}

/**
 * Calculate how much g of alcohol are needed from the given amount of water
 */
function calculateFromWaterGrams(waterGrams, densityDiff) {
    if (!waterGrams || waterGrams <= 0) {
        throw new Error("The amount of water must be greater than 0");
    }

    const waterMl = waterGrams; // because the density of water is 1 g/ml
    const totalAlcohol70InMl = waterMl / (1 - densityDiff);
    const alcoholMl = totalAlcohol70InMl - waterMl;

    return AlcoholConverter.convertVolumeToMass(alcoholMl);
}

/**
 * Calculate the needed amount of alcohol and water to achieve the specific amount in ml
 */
function calculateTotalVolume(final70AlcoholInMl) {
    const alcoholMl = dilutionFormulaFromFinalToInitial(final70AlcoholInMl, DENSITY_DIFF);
    const waterMl = final70AlcoholInMl - alcoholMl;
    return { alcoholMl, waterMl };
}

/**
 * Calculate the needed amount of alcohol and water to achieve the specific amount in grams
 */
function calculateTotalVolumeInGrams(final70AlcoholInMl) {
    const { alcoholMl, waterMl } = calculateTotalVolume(final70AlcoholInMl);
    const alcoholGrams = AlcoholConverter.convertVolumeToMass(alcoholMl);
    const waterGrams = WaterConverter.convertVolumeToMass(waterMl);
    return { alcoholGrams, waterGrams, alcoholMl, waterMl };
}

/**
 * Handler class to process different types of inputs
 */
class Handler {
    static handleTotalVolume(totalVolume) {
        const { alcoholMl, waterMl } = calculateTotalVolume(totalVolume);
        const { alcoholGrams, waterGrams } = calculateTotalVolumeInGrams(totalVolume);

        return {
            alcoholMl: alcoholMl,
            alcoholGrams: alcoholGrams,
            waterMl: waterMl,
            waterMass: waterGrams
        };
    }

    static handleTotalGrams(totalGrams) {
        const magicConstant = 0.3170731707317073; // percentage of water in 70% alcohol
        const waterGrams = totalGrams * magicConstant;
        const alcoholGrams = totalGrams - waterGrams;
        const waterMl = waterGrams;
        const alcoholMl = AlcoholConverter.convertMassToVolume(alcoholGrams);

        return {
            alcoholMl: alcoholMl,
            alcoholGrams: alcoholGrams,
            waterMl: waterMl,
            waterMass: waterGrams
        };
    }

    static handleAlcoholMass(alcoholMass) {
        const waterMass = calculateFromAlcoholGrams(alcoholMass, DENSITY_DIFF);
        const waterMl = WaterConverter.convertMassToVolume(waterMass);
        const alcoholMl = AlcoholConverter.convertMassToVolume(alcoholMass);

        return {
            alcoholMl: alcoholMl,
            alcoholGrams: alcoholMass,
            waterMl: waterMl,
            waterMass: waterMass
        };
    }

    static handleAlcoholVolume(alcoholVolume) {
        const waterMass = calculateFromAlcoholMl(alcoholVolume, DENSITY_DIFF);
        const waterMl = WaterConverter.convertMassToVolume(waterMass);

        return {
            alcoholMl: alcoholVolume,
            alcoholGrams: AlcoholConverter.convertVolumeToMass(alcoholVolume),
            waterMl: waterMl,
            waterMass: waterMass
        };
    }

    static handleWaterMass(waterMass) {
        const alcoholGrams = calculateFromWaterGrams(waterMass, DENSITY_DIFF);
        const alcoholMl = AlcoholConverter.convertMassToVolume(alcoholGrams);
        const waterMl = WaterConverter.convertMassToVolume(waterMass);

        return {
            alcoholMl: alcoholMl,
            alcoholGrams: alcoholGrams,
            waterMl: waterMl,
            waterMass: waterMass
        };
    }
}

// Export for use in HTML
window.AlcoholCalculator = {
    Handler,
    calculateTotalVolume,
    calculateTotalVolumeInGrams,
    calculateFromAlcoholGrams,
    calculateFromAlcoholMl,
    calculateFromWaterGrams,
    DENSITY_DIFF,
    ALCOHOL_PERCENTAGE_TARGET,
    ALCOHOL_PERCENTAGE_INITIAL
};
