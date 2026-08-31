from esphome import automation
import esphome.codegen as cg
from esphome.components import climate_ir
import esphome.config_validation as cv
from esphome.const import CONF_ID
from esphome.types import ConfigType

AUTO_LOAD = ["climate_ir"]

fujitsu_general_ns = cg.esphome_ns.namespace("fujitsu_general")
FujitsuGeneralClimate = fujitsu_general_ns.class_(
    "FujitsuGeneralClimate", climate_ir.ClimateIR
)

CONFIG_SCHEMA = climate_ir.climate_ir_with_receiver_schema(FujitsuGeneralClimate)


async def to_code(config: ConfigType) -> None:
    await climate_ir.new_climate_ir(config)


StepVerticalVaneAction = fujitsu_general_ns.class_(
    "StepVerticalVaneAction", automation.Action
)
StepHorizontalVaneAction = fujitsu_general_ns.class_(
    "StepHorizontalVaneAction", automation.Action
)

FUJITSU_GENERAL_ACTION_SCHEMA = automation.maybe_simple_id(
    {
        cv.GenerateID(): cv.use_id(FujitsuGeneralClimate),
    }
)


# Step the vertical/horizontal vane one preset position action
@automation.register_action(
    "climate.fujitsu_general.step_vertical_vane",
    StepVerticalVaneAction,
    FUJITSU_GENERAL_ACTION_SCHEMA,
    synchronous=True,
)
@automation.register_action(
    "climate.fujitsu_general.step_horizontal_vane",
    StepHorizontalVaneAction,
    FUJITSU_GENERAL_ACTION_SCHEMA,
    synchronous=True,
)
async def fujitsu_general_step_vane_to_code(config, action_id, template_arg, args):
    paren = await cg.get_variable(config[CONF_ID])
    return cg.new_Pvariable(action_id, template_arg, paren)
