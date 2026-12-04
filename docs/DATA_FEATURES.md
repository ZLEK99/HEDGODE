# Data feature audit

## SST-Bohai

- node input: original SST, `sin(day-of-year)`, `cos(day-of-year)`;
- region input: aggregated region observations followed by the same two
  day-of-year features;
- temporal-feature control: node channels 1--2 and region channels 2--3 are
  replaced by constants, with observation inputs and dimensions unchanged.

## PeMS04

- node input: flow, occupancy, speed, time-of-day, day-of-week;
- region input: six aggregated observation channels followed by time-of-day and
  day-of-week;
- temporal-feature control: node channels 3--4 and region channels 6--7 are
  replaced by constants, with observation inputs and dimensions unchanged.

The control is therefore described as **w/o timestamp-derived temporal
features**. It does not remove or alter the target observation channel.

