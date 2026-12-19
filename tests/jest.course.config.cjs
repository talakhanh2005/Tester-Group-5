const upstream = require("./jest.config.js");
const { coverageThreshold, ...sourceConfig } = upstream;
module.exports = {
  ...sourceConfig,
  testMatch: ["<rootDir>/src/course-unit/**/*.test.js"],
  collectCoverage: true,
  collectCoverageFrom: [],
  coverageReporters: ["text", "json-summary", "lcov"],
};
