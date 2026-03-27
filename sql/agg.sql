SELECT
    l.[BookingID],

    AVG(f.[Acceleration_x]) mean_accel_x,
    AVG(f.[Acceleration_y]) mean_accel_y,
    AVG(f.[Acceleration_z]) mean_accel_z,
    AVG(f.[Gyro_x]) mean_gyro_x,
    AVG(f.[Gyro_y]) mean_gyro_y,
    AVG(f.[Gyro_z]) mean_gyro_z,

    AVG(f.[Speed]) mean_speed,

    MIN(f.[Acceleration_x]) min_accel_x,
    MIN(f.[Acceleration_y]) min_accel_y,
    MIN(f.[Acceleration_z]) min_accel_z,
    MIN(f.[Gyro_x]) min_gyro_x,
    MIN(f.[Gyro_y]) min_gyro_y,
    MIN(f.[Gyro_z]) min_gyro_z,

    MAX(f.[Acceleration_x]) max_accel_x,
    MAX(f.[Acceleration_y]) max_accel_y,
    MAX(f.[Acceleration_z]) max_accel_z,
    MAX(f.[Gyro_x]) max_gyro_x,
    MAX(f.[Gyro_y]) max_gyro_y,
    MAX(f.[Gyro_z]) max_gyro_z,

    MAX(f.[Second]) max_second,
    MAX(f.[Speed]) max_speed,

    AVG(f.[Accel_x_change]) mean_accel_x_change,
    AVG(f.[Accel_y_change]) mean_accel_y_change,
    AVG(f.[Accel_z_change]) mean_accel_z_change,
    AVG(f.[Gyro_x_change]) mean_gyro_x_change,
    AVG(f.[Gyro_y_change]) mean_gyro_y_change,
    AVG(f.[Gyro_z_change]) mean_gyro_z_change,

    AVG(f.[Speed_change]) mean_speed_change,

    MAX(f.[Accel_x_change]) max_accel_x_change,
    MAX(f.[Accel_y_change]) max_accel_y_change,
    MAX(f.[Accel_z_change]) max_accel_z_change,
    MAX(f.[Gyro_x_change]) max_gyro_x_change,
    MAX(f.[Gyro_y_change]) max_gyro_y_change,
    MAX(f.[Gyro_z_change]) max_gyro_z_change,

    MAX(f.[Speed_change]) max_speed_change,

    l.Dangerous
FROM
    (SELECT
        *,
        ABS(Acceleration_x - LAG(Acceleration_x, 1, Acceleration_x) OVER (PARTITION BY BookingID ORDER BY [Second])) Accel_x_change,
        ABS(Acceleration_y - LAG(Acceleration_y, 1, Acceleration_y) OVER (PARTITION BY BookingID ORDER BY [Second])) Accel_y_change,
        ABS(Acceleration_z - LAG(Acceleration_z, 1, Acceleration_z) OVER (PARTITION BY BookingID ORDER BY [Second])) Accel_z_change,
        ABS(Gyro_x - LAG(Gyro_x, 1, Gyro_x) OVER (PARTITION BY BookingID ORDER BY [Second])) Gyro_x_change,
        ABS(Gyro_y - LAG(Gyro_y, 1, Gyro_y) OVER (PARTITION BY BookingID ORDER BY [Second])) Gyro_y_change,
        ABS(Gyro_z - LAG(Gyro_z, 1, Gyro_z) OVER (PARTITION BY BookingID ORDER BY [Second])) Gyro_z_change,
        ABS(Speed - LAG(Speed, 1) OVER (PARTITION BY BookingID ORDER BY [Second])) Speed_change
    FROM
        Feature_Cleaned) f
        INNER JOIN
    Label_Cleaned l ON f.BookingID = l.BookingID
GROUP BY
    l.BookingID,
    l.Dangerous;