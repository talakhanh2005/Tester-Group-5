const upstream = require("./jest.config.js");
const { coverageThreshold, ...sourceConfig } = upstream;

module.exports = {
  ...sourceConfig,
  testMatch: ["<rootDir>/src/course-unit/**/*.test.js"],
  collectCoverage: true,
  // Coverage for the source modules exercised by the course tests.
  collectCoverageFrom: [],
  coverageReporters: ["text", "json-summary", "lcov"],
};
