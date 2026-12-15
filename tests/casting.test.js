import { test } from "node:test";
import assert from "node:assert/strict";
import { pickHero, drawEdition } from "../mods/fellowship/casting.js";

const CAST = ["jaina", "varian", "sylvanas", "thrall", "rexxar", "muradin"];
const FIRST = () => 0;
const LAST = () => 0.999;
const rolls = (...values) => () => values.shift();

test("picks at random among the free characters", () => {
  assert.equal(pickHero(CAST, [], FIRST), "jaina");
  assert.equal(pickHero(CAST, [], LAST), "muradin");
  assert.equal(pickHero(CAST, ["jaina", "sylvanas"], FIRST), "varian");
  assert.equal(pickHero(CAST, ["jaina", "sylvanas"], LAST), "muradin");
});

test("never repeats while someone is free", () => {
  for (let i = 0; i < 200; i++) {
    const hero = pickHero(CAST, ["jaina", "varian", "sylvanas", "thrall", "rexxar"]);
    assert.equal(hero, "muradin");
  }
});

test("starts over when everyone is cast", () => {
  assert.equal(pickHero(CAST, CAST, FIRST), "jaina");
  assert.equal(pickHero(CAST, CAST, LAST), "muradin");
  assert.equal(pickHero(CAST, [...CAST, "jaina"], FIRST), "varian");
});

test("fills a gap left by a closed agent before repeating", () => {
  assert.equal(pickHero(CAST, [...CAST, "jaina", "varian"].filter((h) => h !== "thrall"), LAST), "thrall");
});

test("a rare edition comes up 10% of the time", () => {
  assert.equal(drawEdition("sylvanas", rolls(0.099)), "rare");
  assert.equal(drawEdition("sylvanas", rolls(0.1)), null);
  assert.equal(drawEdition("sylvanas", rolls(0.5)), null);
});

test("only Jaina can draw the arcane edition, 1% of the time", () => {
  assert.equal(drawEdition("jaina", rolls(0.009)), "arcane");
  assert.equal(drawEdition("jaina", rolls(0.01, 0.099)), "rare");
  assert.equal(drawEdition("jaina", rolls(0.5, 0.5)), null);
  assert.equal(drawEdition("varian", rolls(0.009)), "rare");
});
