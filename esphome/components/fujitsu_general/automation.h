#pragma once

#include "esphome/core/automation.h"
#include "fujitsu_general.h"

namespace esphome::fujitsu_general {

template<typename... Ts> class StepVerticalVaneAction final : public Action<Ts...> {
 public:
  StepVerticalVaneAction(FujitsuGeneralClimate *parent) : parent_(parent) {}
  void play(const Ts &...x) { this->parent_->step_vertical_vane(); }

 protected:
  FujitsuGeneralClimate *parent_;
};

template<typename... Ts> class StepHorizontalVaneAction final : public Action<Ts...> {
 public:
  StepHorizontalVaneAction(FujitsuGeneralClimate *parent) : parent_(parent) {}
  void play(const Ts &...x) { this->parent_->step_horizontal_vane(); }

 protected:
  FujitsuGeneralClimate *parent_;
};

}  // namespace esphome::fujitsu_general
