import QtQuick

Item {
    id: root

    property url source: ""
    property int slice: 12
    property color fallbackColor: "#15100c"
    property color fallbackBorder: "#6f4931"
    default property alias content: contentLayer.data

    implicitWidth: 240
    implicitHeight: 120

    Rectangle {
        anchors.fill: parent
        radius: 8
        color: root.fallbackColor
        border.color: root.fallbackBorder
        border.width: 1
        visible: root.source == ""
    }

    BorderImage {
        id: frame
        anchors.fill: parent
        visible: root.source != ""
        source: root.source
        border.left: root.slice
        border.right: root.slice
        border.top: root.slice
        border.bottom: root.slice
        horizontalTileMode: BorderImage.Repeat
        verticalTileMode: BorderImage.Repeat
    }

    Item {
        id: contentLayer
        anchors.fill: parent
        anchors.margins: root.slice
    }
}
