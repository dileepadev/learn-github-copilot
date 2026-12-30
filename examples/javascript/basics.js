/**
 * GitHub Copilot basics: JavaScript examples.
 *
 * Each function started as a comment that Copilot turned into code. The first
 * versions looked right and passed their tests, but some had bugs. The notes
 * marked "Review" say what a careful reader found and changed.
 *
 * Run the demo with: node examples/javascript/basics.js
 */

// --- Example 1: Capitalize the first letter of each word in a string ---

/**
 * Capitalize the first letter of each word and lowercase the rest.
 * @param {string} str - Words separated by spaces.
 * @returns {string} The text in title case.
 */
function titleCase(str) {
  return str
    .split(" ")
    .map((word) => word.charAt(0).toUpperCase() + word.slice(1).toLowerCase())
    .join(" ");
}

// --- Example 2: Remove duplicate values from an array ---

/**
 * Remove duplicate values, keeping the first of each.
 * @param {Array} arr - The values. Objects count as equal only if they are the same object.
 * @returns {Array} A new array.
 */
function removeDuplicates(arr) {
  return [...new Set(arr)];
}

// --- Example 3: Deep clone an object ---
// Review: the first version fell back to JSON on old runtimes, which silently
// turned dates into strings. Every supported Node.js version has structuredClone.

/**
 * Make an independent copy of a value, including nested objects.
 * @param {*} obj - The value to copy. Functions cannot be copied.
 * @returns {*} The copy.
 * @throws {DOMException} If the value contains a function.
 */
function deepClone(obj) {
  return structuredClone(obj);
}

// --- Example 4: Debounce a function ---

/**
 * Wrap a function so that it runs only after calls to it have stopped for a while.
 * @param {Function} fn - The function to run. It gets the arguments of the last call.
 * @param {number} delay - How long to wait after the last call, in milliseconds.
 * @returns {Function} The debounced function.
 */
function debounce(fn, delay) {
  let timer;
  return function (...args) {
    clearTimeout(timer);
    timer = setTimeout(() => fn.apply(this, args), delay);
  };
}

// --- Example 5: Check if a number is prime ---
// Review: the first version returned true for 2.5 and NaN, and never finished for
// Infinity, because it did not check that the number is an integer.

/**
 * Check if a number is prime.
 * @param {number} n - The number to check.
 * @returns {boolean} True for primes. False for anything that is not an integer above 1.
 */
function isPrime(n) {
  if (!Number.isInteger(n) || n < 2) return false;
  for (let i = 2; i * i <= n; i++) {
    if (n % i === 0) return false;
  }
  return true;
}

// --- Example 6: Group an array of objects by a property ---
// Review: the first version skipped items whose group was named "constructor",
// "prototype" or "__proto__", so data went missing without an error. Those names are
// safe here, because an object made with Object.create(null) inherits nothing.

/**
 * Group objects by the value of one of their properties.
 * @param {Object[]} arr - The objects to group.
 * @param {string} key - The property to group by.
 * @returns {Object} An object without a prototype that maps each value to its items.
 */
function groupBy(arr, key) {
  return arr.reduce((groups, item) => {
    const group = item[key];
    if (!groups[group]) {
      groups[group] = [];
    }
    groups[group].push(item);
    return groups;
  }, Object.create(null));
}

if (require.main === module) {
  console.log(titleCase("hello world from copilot")); // Hello World From Copilot
  console.log(removeDuplicates([1, 2, 2, 3, 3, 3])); // [ 1, 2, 3 ]
  console.log(deepClone({ a: { b: 1 } })); // { a: { b: 1 } }
  const greet = debounce((name) => console.log(`Hello ${name}`), 100);
  greet("Alice");
  greet("Bob"); // Hello Bob (printed last, after 100 ms)
  console.log(isPrime(17)); // true
  console.log(
    groupBy(
      [
        { name: "Alice", dept: "Engineering" },
        { name: "Bob", dept: "Design" },
        { name: "Carol", dept: "Engineering" },
      ],
      "dept"
    )
  );
}

module.exports = { titleCase, removeDuplicates, deepClone, debounce, isPrime, groupBy };
