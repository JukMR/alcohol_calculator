/**
 * Tests for the browser calculator (docs/js/alcohol-calculator.js).
 *
 * The script attaches its API to `window`, so a minimal stub is enough to load
 * it with Node's built-in test runner: `node --test tests/js`.
 */

import assert from "node:assert/strict";
import path from "node:path";
import test from "node:test";
import { pathToFileURL } from "node:url";

globalThis.window = {};

const scriptPath = path.resolve(import.meta.dirname, "../../docs/js/alcohol-calculator.js");
await import(pathToFileURL(scriptPath).href);

const {
    Handler,
    calculateTotalVolume,
    calculateTotalVolumeInGrams,
    calculateFromAlcoholGrams,
    calculateFromAlcoholMl,
    calculateFromWaterGrams,
    DENSITY_DIFF,
    ALCOHOL_PERCENTAGE_TARGET,
    ALCOHOL_PERCENTAGE_INITIAL,
} = globalThis.window.AlcoholCalculator;

function assertClose(actual, expected, tolerance = 0.01) {
    assert.ok(
        Math.abs(actual - expected) <= tolerance,
        `expected ${actual} to be within ${tolerance} of ${expected}`
    );
}

test("concentration constants match the Python implementation", () => {
    assert.equal(ALCOHOL_PERCENTAGE_TARGET, 70);
    assert.equal(ALCOHOL_PERCENTAGE_INITIAL, 96);
    assertClose(DENSITY_DIFF, 70 / 96);
});

test("calculateTotalVolume splits 500 ml into alcohol and water", () => {
    const { alcoholMl, waterMl } = calculateTotalVolume(500);

    assertClose(alcoholMl, 364.58);
    assertClose(waterMl, 135.42);
    assertClose(alcoholMl + waterMl, 500);
});

test("calculateTotalVolumeInGrams converts the volumes", () => {
    const { alcoholGrams, waterGrams } = calculateTotalVolumeInGrams(500);

    assertClose(alcoholGrams, 291.67);
    assertClose(waterGrams, 135.42);
});

test("alcohol gram and millilitre calculations agree", () => {
    assertClose(calculateFromAlcoholGrams(100, DENSITY_DIFF), 46.43);
    assertClose(calculateFromAlcoholMl(125, DENSITY_DIFF), 46.43);
});

test("calculateFromWaterGrams rejects zero water", () => {
    assert.throws(() => calculateFromWaterGrams(0, DENSITY_DIFF), /greater than 0/);
});

test("Handler.handleTotalVolume returns a complete result", () => {
    const result = Handler.handleTotalVolume(500);

    assertClose(result.alcoholMl, 364.58);
    assertClose(result.alcoholGrams, 291.67);
    assertClose(result.waterMl, 135.42);
    assertClose(result.waterMass, 135.42);
});

test("Handler.handleTotalGrams matches the Python result", () => {
    const result = Handler.handleTotalGrams(100);

    assertClose(result.alcoholMl, 85.37);
    assertClose(result.alcoholGrams, 68.29);
    assertClose(result.waterMass, 31.71);
});

test("Handler handles alcohol inputs consistently", () => {
    const fromMass = Handler.handleAlcoholMass(100);
    const fromVolume = Handler.handleAlcoholVolume(125);

    assertClose(fromMass.alcoholGrams, fromVolume.alcoholGrams);
    assertClose(fromMass.alcoholMl, fromVolume.alcoholMl);
    assertClose(fromMass.waterMass, fromVolume.waterMass);
    assertClose(fromMass.waterMl, fromVolume.waterMl);
});

test("Handler.handleWaterMass uses the water input as is", () => {
    const result = Handler.handleWaterMass(30);

    assertClose(result.waterMass, 30);
    assertClose(result.waterMl, 30);
    assertClose(result.alcoholGrams, 64.62);
    assertClose(result.alcoholMl, 80.77);
});
