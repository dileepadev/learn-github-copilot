/**
 * Tests for examples/javascript/basics.js
 * Run with: node --test examples/javascript/tests/*.test.js
 */

const assert = require("node:assert/strict");
const { describe, it } = require("node:test");

const {
  titleCase,
  removeDuplicates,
  deepClone,
  debounce,
  isPrime,
  groupBy,
} = require("../basics");

describe("titleCase", () => {
  it("capitalizes each word", () => {
    assert.equal(titleCase("hello world"), "Hello World");
  });

  it("lowercases the rest of each word", () => {
    assert.equal(titleCase("HELLO wORLD"), "Hello World");
  });

  it("accepts an empty string", () => {
    assert.equal(titleCase(""), "");
  });
});

describe("removeDuplicates", () => {
  it("keeps the first of each value", () => {
    assert.deepEqual(removeDuplicates([3, 1, 3, 2, 1]), [3, 1, 2]);
  });

  it("does not mix up numbers and strings", () => {
    assert.deepEqual(removeDuplicates([1, "1", 1]), [1, "1"]);
  });

  it("accepts an empty array", () => {
    assert.deepEqual(removeDuplicates([]), []);
  });
});

describe("deepClone", () => {
  it("returns an equal but independent copy", () => {
    const original = { a: 1, b: { c: 2 } };
    const clone = deepClone(original);
    assert.deepEqual(clone, original);
    clone.b.c = 99;
    assert.equal(original.b.c, 2);
  });

  it("keeps dates as dates", () => {
    const date = new Date("2026-12-31T00:00:00Z");
    assert.deepEqual(deepClone({ date }), { date });
  });

  it("throws for functions", () => {
    assert.throws(() => deepClone({ run: () => {} }), { name: "DataCloneError" });
  });
});

describe("debounce", () => {
  it("runs once, with the arguments and this of the last call", (t) => {
    t.mock.timers.enable({ apis: ["setTimeout"] });
    const fn = t.mock.fn();
    const target = { save: debounce(fn, 100) };

    target.save("first");
    t.mock.timers.tick(99);
    target.save("second");
    t.mock.timers.tick(99);
    assert.equal(fn.mock.callCount(), 0);

    t.mock.timers.tick(1);
    assert.equal(fn.mock.callCount(), 1);
    assert.deepEqual(fn.mock.calls[0].arguments, ["second"]);
    assert.equal(fn.mock.calls[0].this, target);
  });

  it("runs again after a pause", (t) => {
    t.mock.timers.enable({ apis: ["setTimeout"] });
    const fn = t.mock.fn();
    const debounced = debounce(fn, 100);

    debounced();
    t.mock.timers.tick(100);
    debounced();
    t.mock.timers.tick(100);
    assert.equal(fn.mock.callCount(), 2);
  });
});

describe("isPrime", () => {
  for (const n of [2, 3, 17, 7919]) {
    it(`${n} is prime`, () => assert.equal(isPrime(n), true));
  }

  for (const n of [1, 0, -5, 4, 9, 49, 2.5, NaN, Infinity]) {
    it(`${n} is not prime`, () => assert.equal(isPrime(n), false));
  }
});

describe("groupBy", () => {
  it("groups items and keeps their order", () => {
    const alice = { name: "Alice", dept: "Engineering" };
    const bob = { name: "Bob", dept: "Design" };
    const carol = { name: "Carol", dept: "Engineering" };
    const groups = groupBy([alice, bob, carol], "dept");
    assert.deepEqual(Object.keys(groups), ["Engineering", "Design"]);
    assert.deepEqual(groups.Engineering, [alice, carol]);
    assert.deepEqual(groups.Design, [bob]);
  });

  for (const word of ["constructor", "prototype", "__proto__"]) {
    it(`keeps items in a group named ${word}`, () => {
      const item = { word };
      assert.deepEqual(groupBy([item], "word")[word], [item]);
      assert.equal({}.polluted, undefined);
    });
  }

  it("returns no groups for an empty array", () => {
    assert.deepEqual(Object.keys(groupBy([], "dept")), []);
  });
});
