//! Orthographic camera projection for the browser-based conceptual hardware viewer.
fn project(x: f64, y: f64, z: f64, yaw: f64, pitch: f64) -> (f64, f64, f64) {
    let (sy, cy) = yaw.sin_cos();
    let (sp, cp) = pitch.sin_cos();
    let xx = x * cy - y * sy;
    let yy = x * sy + y * cy;
    (xx, yy * cp - z * sp, yy * sp + z * cp)
}
#[no_mangle]
pub extern "C" fn project_x(x: f64, y: f64, z: f64, yaw: f64, pitch: f64) -> f64 { project(x,y,z,yaw,pitch).0 }
#[no_mangle]
pub extern "C" fn project_y(x: f64, y: f64, z: f64, yaw: f64, pitch: f64) -> f64 { project(x,y,z,yaw,pitch).1 }
#[no_mangle]
pub extern "C" fn project_depth(x: f64, y: f64, z: f64, yaw: f64, pitch: f64) -> f64 { project(x,y,z,yaw,pitch).2 }
#[cfg(test)]
mod tests {
    use super::*;
    #[test] fn identity() { assert_eq!(project(1.,2.,3.,0.,0.),(1.,2.,3.)); }
    #[test] fn rotation_preserves_length() { let (x,y,z)=project(1.,2.,3.,0.5,0.9); assert!((x*x+y*y+z*z-14.).abs()<1e-10); }
}
